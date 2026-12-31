"""extra import"""
import time
import subprocess
import sys
import time
import unittest

"""core imports"""
from classes.homeAutomation.homeAutomationDevices.sensors.binarySensor import BinarySensor
from classes.scenarios.scenarioManager import *
from tests.commons.testHelpers.testScenarios import *

class Test_scenarioManager_f(ScenariosTests, unittest.TestCase):
    """
        functional testing class of the ScenarioManager

            heritage:
                ScenariosTests

            test scenarios:
                1. The user creates a scenario, launches it, and finds it after a restart
                2. The event of a device launches a scenario
                3. Two scenarios in progress together, one is stopped
                4. A device which does not answer does not stop the scenario
                5. corridor: a motion turns on the lamp, a new motion restarts the wait before it is turned down
                6. the triggers and the conditions are found again after a restart of the program
                7. another part of senna uses the scenarios: its manager is given to its own actions
                8. the scenarios do not load the home automation
    """

    def test_functional_restart(self):
        manager = self.create_scenario_manager(self.create_scenarios_storage())
        scenario = self.create_scenario()
        assert manager.add_scenario(scenario) == manager.add_action(scenario.uuid, ScenarioTool.create_wait_action(0.01, "pause")) == True
        assert manager.run_scenario(scenario.uuid) == manager.wait_scenarios(30) == manager.save_scenarios() == True

        newManager = self.create_scenario_manager(self.create_scenarios_storage())
        found = newManager.get_scenarios_by_name("good night")[0]
        assert (found.uuid, found.scenarioState, found.scenarioExecutionsCount) == (scenario.uuid, "succeeded", 1)
        assert [action.scenarioActionName for action in found.scenarioActions] == ["lamp", "pause"]
        assert newManager.run_scenario(found.uuid) == newManager.wait_scenarios(30) == True
        assert found.scenarioExecutionsCount == 2

    def test_functional_event_of_a_device(self):
        manager = self.create_scenario_manager()
        scenario = self.create_scenario()
        assert manager.add_scenario(scenario) == True

        def on_event(event):
            if type(event).__name__ == "HomeAutomationDeviceValueChanged" and event.targetHomeAutomationDeviceValueKey == "open":
                manager.run_scenario(scenario.uuid)

        # the door opens: the lamp is asked to turn on
        self.deviceManager.on_event = on_event
        assert self.deviceManager.confirm_value(self.relay.uuid, "open", True) == True
        assert manager.wait_scenario(scenario.uuid, 30) == True
        assert self.lamp.get_value("brightness").homeAutomationDeviceValueRequested == 20

    def test_functional_two_scenarios(self):
        manager = self.create_scenario_manager()
        first = self.create_scenario("first", [ScenarioTool.create_wait_action(1000.0)])
        second = self.create_scenario("second", [ScenarioTool.create_wait_action(0.05)])

        for scenario in (first, second):
            assert manager.add_scenario(scenario) == manager.run_scenario(scenario.uuid) == True
        assert manager.stop_scenario(first.uuid) == True
        assert manager.wait_scenarios(30) == True
        assert (first.scenarioState, second.scenarioState) == ("stopped", "succeeded")

    def test_functional_device_which_does_not_answer(self):
        manager = self.create_scenario_manager()
        scenario = self.create_scenario(actions=[DeviceScenarioTool.create_device_action("open", True, SCENARIO_TARGET_DEVICE, self.relay.uuid),
                                                 DeviceScenarioTool.create_device_action("brightness", 20, SCENARIO_TARGET_DEVICE, self.lamp.uuid)])
        assert self.deviceManager.set_device_unreachable(self.relay.uuid) == manager.add_scenario(scenario) == True
        assert manager.run_scenario(scenario.uuid) == manager.wait_scenario(scenario.uuid, 30) == True
        assert self.lamp.get_value("brightness").homeAutomationDeviceValueRequested == 20

        failures = self.scenariosEvents[-1].extraData["failures"]
        assert [(failure["targetUuid"], failure["reason"]) for failure in failures] == [(self.relay.uuid, "deviceNotReachable")]

    def test_functional_corridor(self):
        manager = self.create_scenario_manager()
        # as in a program: the events of the devices are given to the scenarios
        self.deviceManager.on_event = manager.treat_event
        sensor = BinarySensor(homeAutomationDeviceName="motion", homeAutomationDevicePlaceId="corridor", readOnly=False)
        assert self.deviceManager.add_device(sensor) == True

        scenario = self.create_scenario("corridor", [
            DeviceScenarioTool.create_device_action("brightness", 80, SCENARIO_TARGET_DEVICE, self.lamp.uuid),
            ScenarioTool.create_wait_action(1),
            DeviceScenarioTool.create_device_action("brightness", 0, SCENARIO_TARGET_DEVICE, self.lamp.uuid)])
        scenario.scenarioIsRestarted = True
        assert scenario.add_trigger(DeviceScenarioTool.create_motion_trigger("place", "corridor")) == manager.add_scenario(scenario) == True

        start = time.monotonic()
        assert self.deviceManager.confirm_value(sensor.uuid, "detected", True) == True
        time.sleep(0.5)
        assert (scenario.scenarioIsRunning, self.lamp.get_value("brightness").homeAutomationDeviceValueRequested) == (True, 80)

        # end of the motion: nothing. New motion: the wait starts again
        assert self.deviceManager.confirm_value(sensor.uuid, "detected", False) == True
        assert self.deviceManager.confirm_value(sensor.uuid, "detected", True) == True
        assert manager.wait_scenario(scenario.uuid, 30) == True
        assert time.monotonic() - start >= 1.4
        assert (scenario.scenarioExecutionsCount, scenario.scenarioState, self.lamp.get_value("brightness").homeAutomationDeviceValueRequested) == (2, "succeeded", 0)

    def test_functional_triggers_after_restart(self):
        manager = self.create_scenario_manager(self.create_scenarios_storage())
        scenario = self.create_scenario()
        assert manager.add_scenario(scenario) == manager.add_trigger(scenario.uuid, ScenarioTool.create_programmed_task_trigger("every morning")) == manager.add_condition(scenario.uuid, ScenarioTool.create_time_condition("22:00", "06:00")) == True

        loadedScenario = self.create_scenario_manager(self.create_scenarios_storage()).get_scenario(scenario.uuid)
        assert loadedScenario.scenarioTriggers[0].programmedTaskScenarioTriggerTaskName == "every morning"
        assert loadedScenario.scenarioConditions[0].timeScenarioConditionStartHour == "22:00"

    def test_functional_other_part(self):
        class PlayMusicAction(ScenarioAction):
            """
                action of another program: it uses its own manager
            """
            def execute(self, scenario, programManagers):
                programManagers["music"].tags = ["played"]

                return []

        music = MainClass(readOnly=False)
        manager = self.create_scenario_manager()
        scenario = self.create_scenario("evening", [PlayMusicAction(readOnly=False), DeviceScenarioTool.create_device_action("brightness", 20, SCENARIO_TARGET_DEVICE, self.lamp.uuid)])
        assert manager.add_program_manager("music", music) == manager.add_scenario(scenario) == manager.run_scenario(scenario.uuid) == manager.wait_scenario(scenario.uuid, 30) == True
        assert (scenario.scenarioState, music.tags, self.lamp.get_value("brightness").homeAutomationDeviceValueRequested) == ("succeeded", ["played"], 20)

    def test_functional_without_home_automation(self):
        # another program: this one already uses the home automation
        code = "import sys, classes.scenarios.scenarioManager, classes.monitors.scenarioMonitor; print([name for name in sys.modules if name.startswith('classes.homeAutomation')])"
        answer = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True, timeout=60)
        assert answer.stdout.strip() == "[]", answer.stderr