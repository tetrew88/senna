"""extra import"""
import unittest
from unittest import mock

"""core imports"""
from classes.homeAutomation.scenarios.scenarioActions.deviceScenarioAction import DeviceScenarioAction
from classes.scenarios.scenarioActions.launchScenarioAction import LaunchScenarioAction
from classes.scenarios.scenarioConditions.timeScenarioCondition import TimeScenarioCondition
from classes.scenarios.scenarioManager import *
from tests.commons.commonClassTests_u import *
from tests.commons.testHelpers.testScenarios import *

class Test_scenarioManager_u(ScenariosTests, CommonClassTests_u, unittest.TestCase):
    """
        testing class of the ScenarioManager

            heritage:
                ScenariosTests
                CommonClassTests_u

            attributes:
                manager: class to test, with the scenario good night
                scenariosEvents: events received by the on_event of the manager

            test list (in addition to the inherited tests):
                creation
                open
                load_scenarios
                add_program_manager and remove_program_manager
                get methods
                add_scenario
                remove_scenario
                update_scenario
                save_scenario
                add, remove and move an action
                update_action
                scenario in progress which can not be changed
                run_scenario
                run_scenario refused
                thread refused by the computer
                failures
                stop
                wait
                scenario which launches another one
                locked manager
                get_event_classes and get_event_text
                __str__
                add, update and remove a trigger
                add, update and remove a condition
                treat_event
                check_conditions
                restart_scenario
                restart of a scenario which has just ended
                needed rights
    """

    coreClass = ScenarioManager

    def setUp(self):
        ScenariosTests.setUp(self)
        self.manager = self.create_scenario_manager()
        self.instance = self.manager
        self.scenario = self.create_scenario()
        assert self.manager.add_scenario(self.scenario) == True
        self.scenariosEvents.clear()

    def refuse_writing(self):
        """
            method used for simulate a memory card which can not be written
        """
        return mock.patch.multiple(self.manager._elementStorage, save_element=mock.Mock(return_value=False), remove_element=mock.Mock(return_value=False))

    def add_running_scenario(self):
        """
            method used for add a scenario and launch it, it waits for the end of the test
        """
        scenario = self.create_scenario("long", [BlockedAction(scenarioActionName="blocked", readOnly=False)])
        assert self.manager.add_scenario(scenario) == self.manager.run_scenario(scenario.uuid) == BlockedAction.isStarted.wait(30) == True
        self.scenariosEvents.clear()

        return scenario

    def test_creation(self):
        manager = ScenarioManager()
        assert (manager.scenariosCount, manager.runningScenariosCount, manager.get_scenarios(), manager.programManagers) == (0, 0, [], {})

        with self.assertRaises(TypeError):
            ScenarioManager(logFilePath=1)

        for name in ("scenariosCount", "runningScenariosCount", "programManagers"):
            with self.assertRaises(PermissionError):
                setattr(self.manager, name, 1)

    def test_open(self):
        manager = ScenarioManager(readOnly=False)
        assert (manager.open(None), manager.load_scenarios(), ScenarioManager().open(ElementStorage(readOnly=False))) == (False, False, False)

        # the two managers have the same storage: the second one finds the scenario, and nothing is launched
        assert manager.open(self.manager._elementStorage) == True
        scenario = manager.get_scenario(self.scenario.uuid)
        assert (scenario is self.scenario, scenario.scenarioName, scenario.scenarioIsRunning) == (False, "good night", False)

    def test_load_scenarios(self):
        assert self.manager._elementStorage.save_element({"uuid": "damaged"}) == True
        assert self.manager.load_scenarios() == True
        assert (self.manager.scenariosCount, self.get_scenarios_events_names()) == (1, ["FailedLoadScenario"])

        # nothing is lost: it is still in the storage
        assert self.manager.save_scenarios() == True
        assert len(self.manager._elementStorage.read_elements()) == 2

        # the replaced scenario is not followed anymore
        self.scenariosEvents.clear()
        self.scenario.run({HOME_AUTOMATION_DEVICE_MANAGER: self.deviceManager})
        assert self.scenariosEvents == []

        # storage which can not be read: the scenarios do not change
        with mock.patch.object(self.manager._elementStorage, "read_elements", return_value=None):
            assert self.manager.load_scenarios() == False
        assert (self.manager.scenariosCount, self.scenariosEvents[-1].subEvent) == (1, "storage not read")

        self.add_running_scenario()
        assert self.manager.load_scenarios() == False
        assert (self.manager.scenariosCount, self.scenariosEvents[-1].subEvent) == (2, "scenario in progress")

    def test_program_managers(self):
        assert self.manager.programManagers == {HOME_AUTOMATION_DEVICE_MANAGER: self.deviceManager}

        # any manager of the program, for example the one of the music later
        assert self.manager.add_program_manager("music", self.scenario) == True
        assert self.manager.programManagers == {HOME_AUTOMATION_DEVICE_MANAGER: self.deviceManager, "music": self.scenario}
        for values in (("", self.deviceManager), (5, self.deviceManager), ("films", None), ("films", "manager")):
            assert self.manager.add_program_manager(*values) == False

        # a copy is given
        self.manager.programManagers.clear()
        assert self.manager.remove_program_manager("music") == True
        assert self.manager.remove_program_manager("music") == False
        self.manager.lock()
        assert (self.manager.remove_program_manager(HOME_AUTOMATION_DEVICE_MANAGER), self.manager.add_program_manager("music", self.scenario)) == (False, False)
        assert self.manager.programManagers == {HOME_AUTOMATION_DEVICE_MANAGER: self.deviceManager}

    def test_get_methods(self):
        other = self.create_scenario("Evening")
        assert self.manager.add_scenario(other) == True
        assert self.manager.get_scenarios() == [other, self.scenario]
        assert self.manager.get_scenarios_by_name("GOOD night") == [self.scenario]
        assert (self.manager.get_scenarios_by_name("morning"), self.manager.get_scenarios_by_name(1)) == ([], [])
        assert (self.manager.get_scenario("unknown"), self.manager.get_scenario(None), self.manager.get_failures_count("unknown")) == (None, None, 0)
        assert self.manager.get_running_scenarios() == []

        running = self.add_running_scenario()
        assert (self.manager.get_running_scenarios(), self.manager.runningScenariosCount) == ([running], 1)

    def test_add_scenario(self):
        assert self.manager.add_scenario(None) == self.manager.add_scenario(self.scenario) == self.manager.add_scenario(Scenario()) == False

        with self.refuse_writing():
            assert self.manager.add_scenario(self.create_scenario()) == False

        assert [(type(event).__name__, event.subEvent) for event in self.scenariosEvents] == [
            ("FailedRegisterScenario", "scenario not conform"), ("ScenarioAlreadyExists", ""),
            ("FailedRegisterScenario", "scenario locked"), ("FailedRegisterScenario", "scenario not saved")]
        assert self.manager.scenariosCount == 1

        self.scenariosEvents.clear()
        assert self.manager.add_scenario(self.create_scenario("morning")) == True
        assert (self.scenariosEvents[0].targetScenarioName, self.get_scenarios_events_names()) == ("morning", ["ScenarioRegistered"])

    def test_remove_scenario(self):
        with self.refuse_writing():
            assert self.manager.remove_scenario(self.scenario.uuid) == False
        assert self.manager.scenariosCount == 1

        assert self.manager.remove_scenario(self.scenario.uuid) == True
        assert self.manager.remove_scenario(self.scenario.uuid) == False
        assert self.get_scenarios_events_names() == ["FailedUnregisterScenario", "ScenarioUnregistered", "ScenarioNotFound"]
        assert (self.manager.scenariosCount, self.manager._elementStorage.read_elements()) == (0, [])

        self.scenario.run({HOME_AUTOMATION_DEVICE_MANAGER: self.deviceManager})
        assert self.scenariosEvents == []

    def test_update_scenario(self):
        uuid = self.scenario.uuid
        assert self.manager.update_scenario(uuid, {"scenarioName": "night", "scenarioActions": []}) == True
        assert self.scenariosEvents[0].extraData == {"oldValues": {"scenarioName": "good night"}, "newValues": {"scenarioName": "night"}}
        assert self.manager._elementStorage.read_elements()[0]["scenarioData"]["scenarioName"] == "night"

        for updateData in ({"scenarioName": "morning", "isActive": 3}, {"unknown": 1}, None):
            assert self.manager.update_scenario(uuid, updateData) == False
        with self.refuse_writing():
            assert self.manager.update_scenario(uuid, {"scenarioName": "morning"}) == False

        assert self.manager.update_scenario("unknown", {"scenarioName": "morning"}) == False
        assert self.scenario.scenarioName == "night"
        assert self.get_scenarios_events_names() == ["ScenarioUpdated"] + ["FailedUpdateScenario"] * 4 + ["ScenarioNotFound"]

    def test_save_scenario(self):
        assert self.scenario.run({HOME_AUTOMATION_DEVICE_MANAGER: self.deviceManager}) == True
        assert self.manager._elementStorage.read_elements()[0]["scenarioData"]["scenarioExecutionsCount"] == 0
        self.scenariosEvents.clear()

        assert self.manager.save_scenario(self.scenario.uuid) == self.manager.save_scenarios() == True
        assert self.manager._elementStorage.read_elements()[0]["scenarioData"]["scenarioExecutionsCount"] == 1

        with self.refuse_writing():
            assert self.manager.save_scenarios() == False
        assert self.manager.save_scenario("unknown") == False
        assert self.get_scenarios_events_names() == ["ScenarioSaved", "ScenarioSaved", "FailedSaveScenario", "ScenarioNotFound"]

    def test_actions(self):
        uuid = self.scenario.uuid
        wait = ScenarioTool.create_wait_action(0.001, "wait")
        assert self.manager.add_action(uuid, wait, 0) == True
        assert self.manager.move_action(uuid, wait.uuid, 1) == True
        assert self.scenario.scenarioActions[1] is wait
        assert self.scenariosEvents[1].extraData == {"scenarioActionName": "wait", "scenarioActionPosition": 1}
        assert self.manager.remove_action(uuid, wait.uuid) == True
        assert [self.scenariosEvents[index].scenarioActionName for index in (0, 2)] == ["wait", "wait"]
        assert self.get_scenarios_events_names() == ["ScenarioActionAdded", "ScenarioUpdated", "ScenarioActionRemoved"]

        # refused changes
        lamp = self.scenario.scenarioActions[0]
        assert (self.manager.add_action(uuid, 1), self.manager.add_action(uuid, lamp), self.manager.move_action(uuid, lamp.uuid, 5)) == (False, False, False)
        with self.refuse_writing():
            assert (self.manager.add_action(uuid, wait), self.manager.remove_action(uuid, lamp.uuid)) == (False, False)
        assert self.scenario.scenarioActions == [lamp]
        assert self.get_scenarios_events_names() == ["FailedAddScenarioAction", "FailedAddScenarioAction", "FailedUpdateScenario", "FailedAddScenarioAction", "FailedRemoveScenarioAction"]

        # unknown action, then unknown scenario
        assert (self.manager.move_action(uuid, wait.uuid, 0), self.manager.remove_action(uuid, wait.uuid), self.manager.update_action(uuid, wait.uuid, {})) == (False, False, False)
        assert (self.scenariosEvents[0].extraData["scenarioName"], self.get_scenarios_events_names()) == ("good night", ["ScenarioActionNotFound"] * 3)
        assert (self.manager.add_action("unknown", wait), self.manager.move_action("unknown", wait.uuid, 0), self.manager.remove_action("unknown", wait.uuid), self.manager.update_action("unknown", wait.uuid, {})) == (False,) * 4
        assert self.get_scenarios_events_names() == ["ScenarioNotFound"] * 4

    def test_update_action(self):
        uuid = self.scenario.uuid
        lamp = self.scenario.scenarioActions[0]
        assert self.manager.update_action(uuid, lamp.uuid, {"scenarioActionName": "small light", "deviceScenarioActionValueContent": 30}) == True

        # the content of the order can be private: it is not in the event
        event = self.scenariosEvents[0]
        assert (event.targetScenarioActionName, event.extraData["scenarioUuid"]) == ("small light", uuid)
        assert (event.extraData["oldValues"], event.extraData["newValues"]) == ({"scenarioActionName": "lamp"}, {"scenarioActionName": "small light"})

        assert self.manager.update_action(uuid, lamp.uuid, {"scenarioActionName": "lamp", "isActive": 3}) == False
        with self.refuse_writing():
            assert self.manager.update_action(uuid, lamp.uuid, {"deviceScenarioActionValueContent": 40}) == False
        assert (lamp.scenarioActionName, lamp.deviceScenarioActionValueContent) == ("small light", 30)
        assert self.get_scenarios_events_names() == ["ScenarioActionUpdated", "FailedUpdateScenarioAction", "FailedUpdateScenarioAction"]

    def test_scenario_in_progress(self):
        scenario = self.add_running_scenario()
        action = scenario.scenarioActions[0]
        assert self.manager.remove_scenario(scenario.uuid) == self.manager.update_scenario(scenario.uuid, {"scenarioName": "other"}) == False
        assert self.manager.add_action(scenario.uuid, ScenarioTool.create_wait_action(1.0)) == self.manager.update_action(scenario.uuid, action.uuid, {"scenarioActionName": "other"}) == False
        assert {event.subEvent for event in self.scenariosEvents} == {"scenario in progress"}
        assert (scenario.scenarioName, scenario.scenarioActionsCount, action.scenarioActionName) == ("long", 1, "blocked")

    def test_run_scenario(self):
        assert self.manager.run_scenario(self.scenario.uuid) == self.manager.wait_scenario(self.scenario.uuid, 30) == True
        assert (self.scenario.scenarioState, self.lamp.get_value("brightness").homeAutomationDeviceValueRequested) == ("succeeded", 20)
        assert self.scenariosEvents[2].extraData == {"scenarioUuid": self.scenario.uuid, "scenarioName": "good night"}
        assert (self.scenariosEvents[2].scenarioActionDuration >= 0.0, self.scenariosEvents[3].scenarioDuration >= 0.0) == (True, True)
        assert self.get_scenarios_events_names() == ["ScenarioStarted", "ScenarioActionStarted", "ScenarioActionExecuted", "ScenarioExecuted"]

    def test_run_scenario_refused(self):
        uuid = self.scenario.uuid
        self.scenario.isActive = False
        assert self.manager.run_scenario(uuid) == False
        self.scenario.isActive = True
        self.scenario.timeToLive = 1
        with mock.patch.object(Scenario, "isExpired", new_callable=mock.PropertyMock, return_value=True):
            assert self.manager.run_scenario(uuid) == False
        self.scenario.timeToLive = 0
        with mock.patch.object(self.scenario, "can_run", return_value=False):
            assert self.manager.run_scenario(uuid) == False
        # another thread launches it just before
        with mock.patch.object(self.scenario, "start_execution", return_value=False):
            assert self.manager.run_scenario(uuid) == False
        running = self.add_running_scenario()
        assert self.scenariosEvents == []
        assert self.manager.run_scenario(running.uuid) == False
        self.scenario.lock()
        assert self.manager.run_scenario(uuid) == self.manager.run_scenario("unknown") == False
        assert [event.subEvent for event in self.scenariosEvents] == ["scenario in progress", "scenario locked", ""]
        assert self.get_scenarios_events_names() == ["FailedStartScenario", "FailedStartScenario", "ScenarioNotFound"]

    def test_get_launch_refusal(self):
        assert self.manager.get_launch_refusal(self.scenario) == ""
        with mock.patch.object(self.scenario, "can_run", return_value=False):
            assert self.manager.get_launch_refusal(self.scenario) == "scenario not ready"
        with mock.patch.object(Scenario, "isExpired", new_callable=mock.PropertyMock, return_value=True):
            assert self.manager.get_launch_refusal(self.scenario) == "scenario expired"
        self.scenario.isActive = False
        assert self.manager.get_launch_refusal(self.scenario) == "scenario disabled"

    def test_thread_refused(self):
        with mock.patch("classes.scenarios.scenarioManager.threading.Thread", side_effect=RuntimeError("no more thread")):
            assert self.manager.run_scenario(self.scenario.uuid) == False
        assert (self.scenario.scenarioIsRunning, self.scenario.scenarioState, self.scenariosEvents[-1].subEvent) == (False, "stopped", "RuntimeError")
        assert self.get_scenarios_events_names() == ["ScenarioStarted", "ScenarioStopped", "FailedStartScenario"]

        # it can be launched again
        assert self.manager.run_scenario(self.scenario.uuid) == self.manager.wait_scenario(self.scenario.uuid, 30) == True

    def test_failures(self):
        uuid = self.scenario.uuid
        assert self.manager.add_action(uuid, CrashedAction(scenarioActionName="crash", readOnly=False), 0) == True

        for number in (1, 2):
            self.scenariosEvents.clear()
            assert self.manager.run_scenario(uuid) == self.manager.wait_scenario(uuid, 30) == True
            assert self.manager.get_failures_count(uuid) == number

        failed = self.scenariosEvents[2]
        assert (failed.subEvent, failed.targetScenarioActionName, len(failed.extraData["failures"])) == ("ZeroDivisionError", "crash", 1)
        assert (self.scenariosEvents[-1].subEvent, self.scenariosEvents[-1].extraData["failures"]) == ("failures: 1", self.scenario.scenarioLastFailures)
        # the next action was done
        assert self.get_scenarios_events_names() == ["ScenarioStarted", "ScenarioActionStarted", "FailedExecuteScenarioAction", "ScenarioActionStarted", "ScenarioActionExecuted", "FailedExecuteScenario"]

        assert self.manager.remove_action(uuid, self.scenario.scenarioActions[0].uuid) == True
        assert self.manager.run_scenario(uuid) == self.manager.wait_scenario(uuid, 30) == True
        assert self.manager.get_failures_count(uuid) == 0

    def test_stop(self):
        long = self.create_scenario("long", [ScenarioTool.create_wait_action(1000.0), CrashedAction(readOnly=False)])
        assert self.manager.add_scenario(long) == self.manager.run_scenario(long.uuid) == True
        assert (self.manager.stop_scenario(self.scenario.uuid), self.manager.stop_scenario("unknown")) == (False, False)
        assert (self.manager.stop_scenarios(), self.manager.wait_scenarios(30)) == (1, True)
        assert (long.scenarioState, self.manager.get_failures_count(long.uuid)) == ("stopped", 0)
        assert (type(self.scenariosEvents[-1]).__name__, self.scenariosEvents[-1].extraData["scenarioDuration"] >= 0.0) == ("ScenarioStopped", True)
        assert self.manager.stop_scenarios() == 0

    def test_wait(self):
        assert (self.manager.wait_scenario(self.scenario.uuid), self.manager.wait_scenario("unknown"), self.manager.wait_scenarios()) == (True, False, True)
        assert (self.manager.wait_scenario(self.scenario.uuid, "bad"), self.manager.wait_scenarios(-1)) == (False, False)
        assert [ScenarioManager.check_timeout_conformity(timeout) for timeout in (None, 0, 2.5, True, 1e300, "1")] == [True, True, True, False, False, False]
        running = self.add_running_scenario()
        assert (self.manager.wait_scenario(running.uuid, 0.01), self.manager.wait_scenarios(0.01)) == (False, False)
        BlockedAction.endRequest.set()
        assert self.manager.wait_scenarios(30) == True

    def test_launched_scenario(self):
        main = self.create_scenario("evening", [ScenarioTool.create_launch_action(self.scenario.uuid, "launch")])
        assert self.manager.add_scenario(main) == self.manager.run_scenario(main.uuid) == self.manager.wait_scenario(main.uuid, 30) == True
        # the launched scenario gives its events too
        assert self.get_scenarios_events_names() == ["ScenarioRegistered", "ScenarioStarted", "ScenarioActionStarted", "ScenarioStarted", "ScenarioActionStarted",
                                                     "ScenarioActionExecuted", "ScenarioExecuted", "ScenarioActionExecuted", "ScenarioExecuted"]

    def test_triggers(self):
        part = ScenarioTrigger(scenarioTriggerName="first", readOnly=False)
        name = "ScenarioTrigger"
        assert self.manager.add_trigger(self.scenario.uuid, part) == True
        assert self.manager.add_trigger(self.scenario.uuid, part) == False
        assert self.get_scenarios_events_names() == [f"{name}Added", f"FailedAdd{name}"]

        assert self.manager.update_trigger(self.scenario.uuid, part.uuid, {"scenarioTriggerName": "second"}) == True
        event = self.scenariosEvents[-1]
        assert (event.targetScenarioTriggerName, event.extraData["scenarioName"]) == ("second", "good night")
        assert "good night, second" in self.manager.get_event_text(event)
        assert self.manager.update_trigger(self.scenario.uuid, part.uuid, {"scenarioTriggerName": 5}) == False
        assert part.scenarioTriggerName == "second"
        assert self.get_scenarios_events_names() == [f"{name}Updated", f"FailedUpdate{name}"]

        assert (self.manager.update_trigger(self.scenario.uuid, "unknown", {}), self.manager.remove_trigger(self.scenario.uuid, "unknown")) == (False, False)
        assert self.get_scenarios_events_names() == [f"{name}NotFound"] * 2

        # a change which can not be saved is not kept
        with self.refuse_writing():
            assert self.manager.remove_trigger(self.scenario.uuid, part.uuid) == False
        assert self.scenario.scenarioTriggers == [part]
        assert self.manager.remove_trigger(self.scenario.uuid, part.uuid) == True
        assert self.scenario.scenarioTriggers == []
        assert self.get_scenarios_events_names()[-2:] == [f"FailedRemove{name}", f"{name}Removed"]

        # unknown scenario
        assert (self.manager.add_trigger("unknown", part), self.manager.update_trigger("unknown", part.uuid, {}), self.manager.remove_trigger("unknown", part.uuid)) == (False, False, False)
        assert self.get_scenarios_events_names() == ["ScenarioNotFound"] * 3

    def test_conditions(self):
        part = ScenarioCondition(scenarioConditionName="first", readOnly=False)
        name = "ScenarioCondition"
        assert self.manager.add_condition(self.scenario.uuid, part) == True
        assert self.manager.add_condition(self.scenario.uuid, part) == False
        assert self.get_scenarios_events_names() == [f"{name}Added", f"FailedAdd{name}"]

        assert self.manager.update_condition(self.scenario.uuid, part.uuid, {"scenarioConditionName": "second"}) == True
        event = self.scenariosEvents[-1]
        assert (event.targetScenarioConditionName, event.extraData["scenarioName"]) == ("second", "good night")
        assert "good night, second" in self.manager.get_event_text(event)
        assert self.manager.update_condition(self.scenario.uuid, part.uuid, {"scenarioConditionName": 5}) == False
        assert part.scenarioConditionName == "second"
        assert self.get_scenarios_events_names() == [f"{name}Updated", f"FailedUpdate{name}"]

        assert (self.manager.update_condition(self.scenario.uuid, "unknown", {}), self.manager.remove_condition(self.scenario.uuid, "unknown")) == (False, False)
        assert self.get_scenarios_events_names() == [f"{name}NotFound"] * 2

        # a change which can not be saved is not kept
        with self.refuse_writing():
            assert self.manager.remove_condition(self.scenario.uuid, part.uuid) == False
        assert self.scenario.scenarioConditions == [part]
        assert self.manager.remove_condition(self.scenario.uuid, part.uuid) == True
        assert self.scenario.scenarioConditions == []
        assert self.get_scenarios_events_names()[-2:] == [f"FailedRemove{name}", f"{name}Removed"]

        # unknown scenario
        assert (self.manager.add_condition("unknown", part), self.manager.update_condition("unknown", part.uuid, {}), self.manager.remove_condition("unknown", part.uuid)) == (False, False, False)
        assert self.get_scenarios_events_names() == ["ScenarioNotFound"] * 3

    def test_treat_event(self):
        assert self.manager.treat_event(Event(event="door")) == 0
        assert self.scenario.add_trigger(CrashedTrigger(readOnly=False)) == self.scenario.add_trigger(EventTrigger(scenarioTriggerName="all", readOnly=False)) == True

        # the trigger which crashes does not prevent the other one
        assert self.manager.treat_event(Event(event="door")) == 1
        assert self.manager.wait_scenario(self.scenario.uuid) == True
        events = self.scenariosEvents[:2]
        assert ([type(event).__name__ for event in events], [event.subEvent for event in events]) == (["FailedCheckScenarioTrigger", "ScenarioTriggerFired"], ["ZeroDivisionError", "door"])

        assert (self.manager.treat_event(None), self.manager.treat_event("door")) == (0, 0)

        # disabled trigger, then disabled scenario
        self.scenario.scenarioTriggers[1].isActive = False
        assert self.manager.treat_event(Event()) == 0
        self.scenario.scenarioTriggers[1].isActive = True
        self.scenario.isActive = False
        assert self.manager.treat_event(Event()) == 0
        self.scenario.isActive = True
        self.manager.lock()
        assert self.manager.treat_event(Event()) == 0

    def test_check_conditions(self):
        assert self.scenario.add_trigger(EventTrigger(readOnly=False)) == self.scenario.add_condition(TimeScenarioCondition(readOnly=False)) == True
        assert self.manager.treat_event(Event()) == 1
        assert self.manager.wait_scenario(self.scenario.uuid) == True
        self.scenariosEvents.clear()

        # one refusal is enough, a condition which crashes refuses too
        for condition, name in [(ScenarioCondition(readOnly=False), "ScenarioConditionNotFulfilled"), (CrashedCondition(readOnly=False), "FailedCheckScenarioCondition")]:
            assert self.scenario.add_condition(condition) == True
            assert self.manager.treat_event(Event()) == 0
            assert self.get_scenarios_events_names() == [name]
            condition.isActive = False

        # launched by hand: the user decides
        assert self.scenario.add_condition(ScenarioCondition(readOnly=False)) == self.manager.run_scenario(self.scenario.uuid) == self.manager.wait_scenario(self.scenario.uuid) == True

    def test_restart(self):
        scenario = self.create_scenario("corridor", [ScenarioTool.create_wait_action(30, "wait")])
        assert scenario.add_trigger(EventTrigger(readOnly=False)) == self.manager.add_scenario(scenario) == True
        self.scenario.isActive = False
        assert (self.manager.treat_event(Event()), self.manager.treat_event(Event())) == (1, 0)

        # the scenario accepts to start again
        scenario.scenarioIsRestarted = True
        oldThread = self.manager._scenarioThreads[scenario.uuid]
        assert self.manager.treat_event(Event()) == 1
        oldThread.join(30)
        assert (scenario.scenarioIsRunning, scenario.scenarioExecutionsCount) == (True, 2)
        # a new execution is in progress: it is the one which is waited
        assert self.manager.wait_scenario(scenario.uuid, 0.01) == False

        # stopped by the user: it does not start again
        assert self.manager.stop_scenario(scenario.uuid) == self.manager.wait_scenario(scenario.uuid, 30) == True
        assert (scenario.scenarioIsRunning, scenario.scenarioState) == (False, "stopped")
        assert self.manager.restart_scenario("unknown") == False

    def test_restart_which_has_just_ended(self):
        # the thread which ends has already read the request: it launches the scenario itself
        def stop():
            self.manager._restartsAsked.clear()
            return False

        with mock.patch.object(self.scenario, "stop", stop):
            assert self.manager.restart_scenario(self.scenario.uuid) == True
        assert self.scenario.scenarioExecutionsCount == 0

    def test_locked_manager(self):
        self.manager.lock()
        uuid = self.scenario.uuid
        assert (self.manager.add_scenario(self.create_scenario()), self.manager.run_scenario(uuid), self.manager.remove_scenario(uuid), self.manager.load_scenarios()) == (False,) * 4
        assert (self.scenariosEvents, self.manager.scenariosCount) == ([], 1)

    def test_events(self):
        classes = self.manager.get_event_classes()
        assert "opened" in classes

        for eventClass, values, text in [(classes["failedStart"], {"targetScenarioName": "night", "subEvent": "scenario disabled"}, "failed start scenario: night (scenario disabled)"),
                                         (classes["actionAdded"], {"targetScenarioName": "night", "scenarioActionName": "wait"}, "scenario action added: night, wait"),
                                         (classes["actionExecuted"], {"targetScenarioActionName": "wait", "extraData": {"scenarioName": "night"}}, "scenario action executed: night, wait"),
                                         (classes["notFound"], {}, "scenario not found")]:
            assert self.manager.get_event_text(eventClass(**values)) == text

    def test__str__(self):
        assert "scenariosCount: 1" in str(self.manager)
        self.manager._managerName = 1
        assert str(self.manager) == NOT_CONFORM_TEXT

    def test_needed_rights(self):
        opening = self.create_scenario("opening", [DeviceScenarioAction(deviceScenarioActionTargetId=self.relay.uuid, deviceScenarioActionValueKey="open")])
        assert self.manager.add_scenario(opening) == True
        launch = LaunchScenarioAction(launchScenarioActionScenarioId=opening.uuid)
        assert self.manager.get_actions_rights([]) == self.manager.get_actions_rights([LaunchScenarioAction(launchScenarioActionScenarioId="unknown")]) == []
        assert self.manager.get_launch_rights(opening.uuid) == ["launchScenarios", "openDoors"]
        assert self.manager.get_writing_rights([launch, launch]) == ["manageScenarios", "openDoors"]
        assert self.manager.get_launch_rights("unknown") == []

        # two scenarios which launch each other
        assert opening.add_action(LaunchScenarioAction(launchScenarioActionScenarioId=opening.uuid, readOnly=False)) == True
        assert self.manager.get_launch_rights(opening.uuid) == ["launchScenarios", "openDoors"]
