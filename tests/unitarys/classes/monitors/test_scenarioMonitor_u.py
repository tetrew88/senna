"""extra import"""
import unittest
from unittest import mock

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorOperationErrors.failedCheckScenarios import FailedCheckScenarios
from classes.events.monitorEvents.scenarioMonitorEvents.scenarioMonitorOperationEvents.scenarioMonitorStarted import ScenarioMonitorStarted
from classes.events.monitorEvents.scenarioMonitorEvents.scenarioMonitorOperationEvents.scenarioMonitorStopped import ScenarioMonitorStopped
from classes.monitors.scenarioMonitor import *
from tests.commons.commonClassTests_u import *
from tests.commons.testHelpers.testScenarios import *

class Test_scenarioMonitor_u(ScenariosTests, CommonClassTests_u, unittest.TestCase):
    """
        testing class of the ScenarioMonitor

            heritage:
                ScenariosTests
                CommonClassTests_u

            attributes:
                manager: manager of the watched scenario good night
                monitor: class to test, the checks are done by the tests: it is not started in the background
                events: events received by the on_event of the monitor

            test list (in addition to the inherited tests):
                creation
                properties
                set_scenario_manager
                monitor without manager
                blocked scenario
                get_maximum_duration
                repeated failures
                changed problem
                removed scenario
                error during a check
                start and stop
                event text and log level
                __str__
    """

    coreClass = ScenarioMonitor

    def setUp(self):
        ScenariosTests.setUp(self)
        self.manager = self.create_scenario_manager()
        self.scenario = self.create_scenario()
        assert self.manager.add_scenario(self.scenario) == True
        self.monitor = ScenarioMonitor(monitorName="testMonitor", monitorInterval=60, id=1, readOnly=False, description="testDescription")
        self.instance = self.monitor
        assert self.monitor.set_scenario_manager(self.manager) == True
        self.events = []
        self.monitor.on_event = self.events.append

    def check(self):
        """
            method used for do a check and get its new events

                return:
                    list of tuple (class of the event, name of the scenario)
        """
        self.events.clear()
        self.monitor.check()

        return [(type(event), event.targetScenarioName) for event in self.events]

    def launch_blocked_scenario(self):
        """
            method used for launch the scenario with an action which does not end
        """
        assert self.manager.add_action(self.scenario.uuid, BlockedAction(readOnly=False)) == self.manager.run_scenario(self.scenario.uuid) == True

    def test_creation(self):
        monitor = ScenarioMonitor()
        assert isinstance(monitor, Monitor) == True
        assert (monitor.scenarioManager, monitor.monitorInterval, monitor.monitorScenarioCount, monitor.monitorProblemCount, monitor.get_problems()) == (None, MONITOR_INTERVAL, 0, 0, {})

        with self.assertRaises(TypeError):
            ScenarioMonitor(monitorName=1)

    def test_properties(self):
        assert self.monitor.scenarioManager is self.manager

        for name in ["scenarioManager", "monitorScenarioCount", "monitorProblemCount"]:
            with self.assertRaises(PermissionError):
                setattr(self.monitor, name, 1)

    def test_set_scenario_manager(self):
        assert self.monitor.check() == True
        assert self.monitor.monitorScenarioCount == 1
        assert self.monitor.set_scenario_manager(None) == False
        assert self.monitor.monitorScenarioCount == 1

        # the scenarios of the previous manager are forgotten
        assert self.monitor.set_scenario_manager(ScenarioManager()) == True
        assert self.monitor.monitorScenarioCount == 0
        assert ScenarioMonitor().set_scenario_manager(self.manager) == False

    def test_monitor_without_manager(self):
        assert ScenarioMonitor(readOnly=False).check() == False

    def test_blocked_scenario(self):
        self.launch_blocked_scenario()
        assert self.check() == []
        self.scenario._executionStart -= SCENARIO_BLOCKED_DURATION
        assert self.check() == [(ScenarioBlocked, "good night")]
        assert self.events[0].scenarioDuration >= SCENARIO_BLOCKED_DURATION
        assert (self.monitor.get_problems(), self.monitor.monitorProblemCount) == ({self.scenario.uuid: SCENARIO_BLOCKED_PROBLEM}, 1)

        # signaled only one time, but the check is still bad
        assert self.check() == []
        assert self.monitor.check() == False

        BlockedAction.endRequest.set()
        assert self.manager.wait_scenarios(30) == True
        assert self.check() == [(ScenarioRecovered, "good night")]
        assert self.events[0].scenarioProblem == SCENARIO_BLOCKED_PROBLEM
        assert self.monitor.check() == True

    def test_get_maximum_duration(self):
        # the waits of the scenario are not a problem
        assert self.monitor.get_maximum_duration(self.scenario) == SCENARIO_BLOCKED_DURATION
        assert self.manager.add_action(self.scenario.uuid, ScenarioTool.create_wait_action(1200.0)) == True
        assert self.monitor.get_maximum_duration(self.scenario) == SCENARIO_BLOCKED_DURATION + 1200

        class ShortMonitor(ScenarioMonitor):
            def get_maximum_duration(self, scenario):
                return -1

        monitor = ShortMonitor(readOnly=False)
        assert monitor.set_scenario_manager(self.manager) == monitor.check() == True
        self.launch_blocked_scenario()
        assert monitor.check() == False
        self.manager.stop_scenarios()

    def test_repeated_failures(self):
        self.manager.add_action(self.scenario.uuid, CrashedAction(readOnly=False))

        for number in range(SCENARIO_MAXIMUM_FAILURES):
            assert self.check() == []
            assert self.manager.run_scenario(self.scenario.uuid) == self.manager.wait_scenarios(30) == True

        assert self.check() == [(ScenarioFailedRepeatedly, "good night")]
        assert self.events[0].scenarioFailuresCount == 3
        assert (self.check(), self.monitor.get_problems()) == ([], {self.scenario.uuid: SCENARIO_FAILED_PROBLEM})
        self.manager.remove_action(self.scenario.uuid, self.scenario.scenarioActions[1].uuid)
        assert self.manager.run_scenario(self.scenario.uuid) == self.manager.wait_scenarios(30) == True
        assert self.check() == [(ScenarioRecovered, "good night")]
        assert self.events[0].scenarioProblem == SCENARIO_FAILED_PROBLEM

    def test_changed_problem(self):
        self.manager._failuresCounts[self.scenario.uuid] = 5
        assert self.check() == [(ScenarioFailedRepeatedly, "good night")]
        self.launch_blocked_scenario()
        self.scenario._executionStart -= SCENARIO_BLOCKED_DURATION
        assert self.check() == [(ScenarioRecovered, "good night"), (ScenarioBlocked, "good night")]

    def test_removed_scenario(self):
        self.manager._failuresCounts[self.scenario.uuid] = 5
        self.check()
        self.manager.remove_scenario(self.scenario.uuid)
        assert (self.check(), self.monitor.get_problems(), self.monitor.monitorScenarioCount) == ([], {}, 0)

    def test_error_during_a_check(self):
        with mock.patch.object(self.monitor, "get_problem", side_effect=RuntimeError("valeur-secrete")):
            assert self.monitor.check() == False
        assert [(type(event), event.subEvent) for event in self.events] == [(FailedCheckScenarios, "RuntimeError")]
        assert self.monitor.check() == True

    def test_start_and_stop(self):
        assert self.monitor.start() == self.monitor.stop(30) == True
        assert [type(event) for event in self.events] == [ScenarioMonitorStarted, ScenarioMonitorStopped]
        assert self.events[0].targetMonitorName == "testMonitor"

    def test_event_text_and_log_level(self):
        for event, text, level in [(ScenarioBlocked(targetScenarioName="night"), "scenario blocked: night", "WARNING"),
                                   (ScenarioFailedRepeatedly(targetScenarioName="night"), "scenario failed repeatedly: night", "WARNING"),
                                   (ScenarioRecovered(targetScenarioName="night", scenarioProblem="failed"), "scenario recovered: night (failed)", "INFO"),
                                   (ScenarioMonitorStarted(), "scenario monitor started", "INFO"),
                                   (FailedCheckScenarios(subEvent="OSError"), "failed check scenarios: OSError", "ERROR")]:
            assert (self.monitor.get_event_text(event), self.monitor.get_event_log_level(event)) == (text, level)

    def test__str__(self):
        self.monitor.check()
        assert "monitorScenarioCount: 1" in str(self.monitor)
        self.monitor._monitorName = 1
        assert str(self.monitor) == NOT_CONFORM_TEXT
