"""extra import"""
import threading
import unittest

"""core imports"""
from classes.scenarios.scenarioManager import *
from tests.commons.testHelpers.testScenarios import *

class Test_scenarioManager_s(ScenariosTests, unittest.TestCase):
    """
        security testing class of the ScenarioManager

            heritage:
                ScenariosTests

            test scenarios:
                1. A secret content is never in the log, the events, the manager or the file
                2. A scenario interrupted by the end of the program does not start again
                3. An error of on_event does not stop the manager or the scenario
                4. A scenario launched by several threads is only launched one time
                5. The event of a device and the change of a scenario at the same time do not block the two managers
                6. A scenario which launches itself does not turn without end
                7. the text of the error of a trigger or of a condition of a mod is never in an event
                8. many events at the same time never launch the same scenario two times
    """

    def create_secret_scenario(self):
        """
            method used for create a scenario which opens the door with its secret code, then crashes
        """
        return self.create_scenario("door", [DeviceScenarioTool.create_device_action("code", RELAY_CODE, SCENARIO_TARGET_DEVICE, self.relay.uuid, actionName="door"), CrashedAction(readOnly=False)])

    def test_security_private_informations(self):
        manager = self.create_scenario_manager(self.create_scenarios_storage())
        scenario = self.create_secret_scenario()
        assert manager.add_scenario(scenario) == True
        action = scenario.scenarioActions[0]
        assert manager.run_scenario(scenario.uuid) == manager.wait_scenario(scenario.uuid, 30) == True
        assert manager.update_action(scenario.uuid, action.uuid, {"deviceScenarioActionValueContent": RELAY_CODE * 2}) == True
        assert manager.update_scenario(scenario.uuid, {"scenarioActions": scenario.scenarioActions, "scenarioName": "gate"}) == True
        assert manager.update_action(scenario.uuid, action.uuid, {"deviceScenarioActionValueContent": [RELAY_CODE]}) == False
        assert manager.update_scenario(scenario.uuid, {"scenarioActions": RELAY_CODE}) == False
        assert manager.save_scenarios() == manager.remove_action(scenario.uuid, action.uuid) == manager.remove_scenario(scenario.uuid) == True
        assert manager.add_scenario(self.create_secret_scenario()) == True
        assert len(self.scenariosEvents) >= 12

        with open(manager.logFilePath, encoding=BYTES_ENCODING) as logFile:
            exported = [logFile.read(), str(manager), manager.to_json(), *[event.to_json() for event in self.scenariosEvents], *[str(event) for event in self.scenariosEvents]]
        with open(os.path.join(self.directory, "scenarios", "scenarios.sen"), "rb") as file:
            exported.append(file.read().decode("latin-1"))
        for text in exported:
            assert RELAY_CODE not in text

    def test_security_interrupted_scenario(self):
        manager = self.create_scenario_manager(self.create_scenarios_storage())
        scenario = self.create_scenario(actions=[BlockedAction(readOnly=False)])
        assert manager.add_scenario(scenario) == manager.run_scenario(scenario.uuid) == manager.save_scenarios() == True

        # the program is stopped during the execution, then started again
        newManager = self.create_scenario_manager(self.create_scenarios_storage())
        found = newManager.get_scenario(scenario.uuid)
        assert (found.scenarioState, newManager.runningScenariosCount) == ("stopped", 0)

    def test_security_error_of_on_event(self):
        def on_event(event):
            raise RuntimeError(RELAY_CODE)

        manager = self.create_scenario_manager()
        manager.on_event = on_event
        scenario = self.create_scenario()
        assert manager.add_scenario(scenario) == manager.run_scenario(scenario.uuid) == manager.wait_scenario(scenario.uuid, 30) == True
        assert scenario.scenarioState == "succeeded"

        with open(manager.logFilePath, encoding=BYTES_ENCODING) as logFile:
            text = logFile.read()
        assert ("on_event failed: RuntimeError" in text, RELAY_CODE in text) == (True, False)

    def test_security_several_threads(self):
        manager = self.create_scenario_manager()
        scenario = self.create_scenario(actions=[BlockedAction(readOnly=False)])
        assert manager.add_scenario(scenario) == True
        answers = []
        threads = [threading.Thread(target=lambda: answers.append(manager.run_scenario(scenario.uuid))) for number in range(20)]

        for thread in threads:
            thread.start()
        for thread in threads:
            thread.join(30)

        BlockedAction.endRequest.set()
        assert manager.wait_scenario(scenario.uuid, 30) == True
        assert (answers.count(True), len(answers), scenario.scenarioExecutionsCount) == (1, 20, 1)

    def test_security_two_managers(self):
        manager = self.create_scenario_manager()
        scenario = self.create_scenario()
        assert manager.add_scenario(scenario) == True

        # each manager calls the other one in its on_event
        def on_device_event(event):
            manager.run_scenario(scenario.uuid)

        def on_scenario_event(event):
            if type(event).__name__ == "ScenarioUpdated":
                self.deviceManager.cancel_request(self.lamp.uuid, "brightness")

        self.deviceManager.on_event = on_device_event
        manager.on_event = on_scenario_event

        def confirm():
            for number in range(50):
                self.deviceManager.confirm_value(self.relay.uuid, "open", number % 2 == 0)

        def update():
            for number in range(50):
                manager.update_scenario(scenario.uuid, {"scenarioName": f"night {number}"})

        threads = [threading.Thread(target=function, daemon=True) for function in (confirm, update)]

        for thread in threads:
            thread.start()
        for thread in threads:
            thread.join(60)
        assert [thread.is_alive() for thread in threads] == [False, False]

        # end of the calls between the two managers, then of the last execution
        self.deviceManager.on_event = lambda event: None
        assert manager.wait_scenarios(30) == True

    def test_security_loop(self):
        manager = self.create_scenario_manager()
        scenario = self.create_scenario()
        assert manager.add_scenario(scenario) == manager.add_action(scenario.uuid, ScenarioTool.create_launch_action(scenario.uuid)) == True
        assert manager.run_scenario(scenario.uuid) == manager.wait_scenario(scenario.uuid, 30) == True
        assert (scenario.scenarioExecutionsCount, scenario.scenarioLastFailures[0]["reason"]) == (1, "scenarioNotLaunched")

    def test_security_parts_which_crash(self):
        manager = self.create_scenario_manager()
        scenario = self.create_scenario()
        assert manager.add_scenario(scenario) == scenario.add_trigger(CrashedTrigger(readOnly=False)) == scenario.add_trigger(EventTrigger(readOnly=False)) == scenario.add_condition(CrashedCondition(readOnly=False)) == True
        assert manager.treat_event(Event()) == 0

        assert len(self.scenariosEvents) >= 2
        for event in self.scenariosEvents:
            assert RELAY_CODE not in str(event) and RELAY_CODE not in str(event.to_dict())

    def test_security_many_events(self):
        manager = self.create_scenario_manager()
        scenario = self.create_scenario("blocked", [BlockedAction(readOnly=False)])
        assert scenario.add_trigger(EventTrigger(readOnly=False)) == manager.add_scenario(scenario) == True
        answers = []
        threads = [threading.Thread(target=lambda: answers.append(manager.treat_event(Event()))) for number in range(10)]

        for thread in threads:
            thread.start()
        for thread in threads:
            thread.join(30)

        BlockedAction.endRequest.set()
        assert manager.wait_scenario(scenario.uuid, 30) == True
        assert (len(answers), scenario.scenarioExecutionsCount) == (10, 1)