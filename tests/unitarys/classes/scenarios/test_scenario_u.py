"""extra import"""
import unittest

"""core imports"""
from classes.scenarios.scenario import *
from classes.scenarios.scenarioActions.waitScenarioAction import WaitScenarioAction
from tests.commons.commonClassTests_u import *

class Test_scenario_u(CommonClassTests_u, unittest.TestCase):
    """
        testing class of the Scenario

            test list:
                creation
                scenarioName
                scenarioActions
                readonly properties
                add, remove and move an action
                can_run and run
                action which crashes
                on_action_ended which crashes
                stop
                execute_actions and get_execution_duration
                manager warned during the execution
                damaged data
                update and from_dict
                triggers
                conditions
                scenarioIsRestarted
                record saved before the triggers
    """

    coreClass = Scenario

    class OkAction(ScenarioAction):
        """
            action which always succeeds
        """
        def execute(self, scenario, programManagers):
            return []

    class CrashAction(ScenarioAction):
        """
            action of a mod which crashes
        """
        def execute(self, scenario, programManagers):
            raise ZeroDivisionError("message-secret")

    class BadAction(ScenarioAction):
        """
            action of a mod which forgets its answer
        """
        def execute(self, scenario, programManagers):
            return None

    def setUp(self):
        self.actions = [WaitScenarioAction(scenarioActionName=name, waitScenarioActionDuration=0.001, readOnly=False) for name in ("first", "second", "third")]
        self.instance = Scenario(scenarioName="good night", scenarioActions=self.actions, id=1, readOnly=False)

    def get_names(self):
        """
            method used for get the names of the actions, in their order
        """
        return [action.scenarioActionName for action in self.instance.scenarioActions]

    def test_creation(self):
        scenario = Scenario()
        assert (scenario.scenarioName, scenario.scenarioActions, scenario.scenarioActionsCount, scenario.scenarioState, scenario.scenarioExecutionsCount) == ("", [], 0, "waiting", 0)
        assert (scenario.scenarioLastFailures, scenario.scenarioLastExecutionDatetime, scenario.scenarioLastExecutionDatetimeIsoFormat, scenario.strScenarioLastExecutionDatetime) == ([], None, "", "")
        assert "'first', 'second', 'third'" in str(self.instance)

    def test_scenarioName(self):
        self.instance.scenarioName = "morning"
        assert self.instance.scenarioName == "morning"
        assert self.instance.check_scenarioName_conformity() == True
        assert self.instance.update({"scenarioName": "morning"}) == True

        for value in ["line\nbreak", " space", "a" * 101, 1, None]:
            with self.assertRaises(TypeError):
                self.instance.scenarioName = value
            with self.assertRaises(TypeError):
                type(self.instance)(scenarioName=value)

        self.instance._scenarioName = ["line\nbreak", " space", "a" * 101, 1, None][0]
        assert self.instance.check_scenarioName_conformity() == False
        assert (self.instance.isConform, self.instance.to_dict(), str(self.instance)) == (False, {}, NOT_CONFORM_TEXT)

        locked = type(self.instance)()
        with self.assertRaises(PermissionError):
            locked.scenarioName = "morning"

    def test_scenarioActions(self):
        for value in (1, [1], [self.actions[0], self.actions[0]]):
            with self.assertRaises(TypeError):
                self.instance.scenarioActions = value
            with self.assertRaises(TypeError):
                Scenario(scenarioActions=value)

        # the list is a copy, the actions are the ones of the scenario
        self.instance.scenarioActions.clear()
        assert self.instance.scenarioActionsCount == 3
        assert self.instance.scenarioActions[0] is self.actions[0]

        assert self.instance.update({"scenarioActions": self.actions[:1]}) == True
        assert self.get_names() == ["first"]

        self.instance.lock()
        assert self.instance.scenarioActions[0].readOnly == True
        assert self.instance.scenarioActions[0] is not self.actions[0]
        with self.assertRaises(PermissionError):
            self.instance.scenarioActions = []

        self.instance._scenarioActions = [1]
        assert self.instance.check_scenarioActions_conformity() == False

    def test_readonly_properties(self):
        assert self.instance.run() == True
        assert self.instance.scenarioLastExecutionDatetimeIsoFormat == self.instance.scenarioLastExecutionDatetime.isoformat()
        assert self.instance.strScenarioLastExecutionDatetime != ""

        for name in ("scenarioActionsCount", "scenarioState", "scenarioIsRunning", "scenarioExecutionsCount", "scenarioLastFailures", "scenarioLastExecutionDatetime", "scenarioLastExecutionDatetimeIsoFormat", "strScenarioLastExecutionDatetime"):
            with self.assertRaises(PermissionError):
                setattr(self.instance, name, None)

    def test_actions_methods(self):
        new = self.OkAction(scenarioActionName="new")
        assert self.instance.add_action(new, 1) == True
        assert self.get_names() == ["first", "new", "second", "third"]
        assert self.instance.get_action(new.uuid) is new
        assert (self.instance.add_action(new), self.instance.add_action(1)) == (False, False)

        assert self.instance.move_action(new.uuid, 3) == True
        assert self.get_names() == ["first", "second", "third", "new"]

        for position in (-1, 4, True, "0"):
            assert self.instance.move_action(new.uuid, position) == False
        for position in (-1, 5, True, "0"):
            assert self.instance.add_action(self.OkAction(), position) == False

        assert self.instance.remove_action(new.uuid) == True
        assert (self.instance.remove_action(new.uuid), self.instance.move_action(new.uuid, 0), self.instance.get_action(new.uuid)) == (False, False, None)
        assert self.instance.add_action(new) == True
        assert self.get_names()[-1] == "new"

        self.instance.lock()
        assert (self.instance.add_action(self.OkAction()), self.instance.remove_action(new.uuid), self.instance.move_action(new.uuid, 0)) == (False, False, False)

    def test_run(self):
        assert self.instance.can_run() == True
        assert self.instance.run() == True
        assert (self.instance.scenarioState, self.instance.scenarioExecutionsCount, self.instance.scenarioLastFailures) == ("succeeded", 1, [])

        # a disabled action is ignored
        failing = ScenarioAction(scenarioActionName="unknown", readOnly=False)
        assert self.instance.add_action(failing, 0) == True
        failing.disable()
        assert self.instance.run() == True

        failing.activate()
        assert self.instance.run() == False
        assert (self.instance.scenarioState, self.instance.scenarioExecutionsCount) == ("failed", 3)
        assert self.instance.scenarioLastFailures == [{"actionUuid": failing.uuid, "actionName": "unknown", "targetUuid": "", "reason": "actionUnknown"}]
        assert self.instance.end_execution() == False

        self.instance.disable()
        assert (self.instance.can_run(), self.instance.run(), Scenario().run()) == (False, False, False)

    def test_action_which_crashes(self):
        ended = []
        self.instance.scenarioActions = [self.CrashAction(), self.BadAction(), self.OkAction()]
        self.instance.on_action_ended = lambda action, failures: ended.append((type(action), len(failures)))

        assert self.instance.run() == False
        assert ended == [(self.CrashAction, 1), (self.BadAction, 1), (self.OkAction, 0)]
        assert [failure["reason"] for failure in self.instance.scenarioLastFailures] == ["ZeroDivisionError", "answerNotConform"]

    def test_on_action_ended_which_crashes(self):
        def on_action_ended(action, failures):
            raise RuntimeError("error of the mod")

        self.instance.on_action_ended = on_action_ended
        assert self.instance.run() == True

    def test_stop(self):
        assert self.instance.stop() == False

        # the first action stops the scenario: the other ones are not done
        ended = []

        def on_action_ended(action, failures):
            ended.append(action)
            assert self.instance.can_run() == False
            assert self.instance.from_dict(Scenario().to_dict()) == False
            assert self.instance.stop() == True

        self.instance.on_action_ended = on_action_ended
        assert self.instance.run() == False
        assert (self.instance.scenarioState, ended) == ("stopped", [self.actions[0]])

        # the next execution is not stopped
        self.instance.on_action_ended = lambda action, failures: None
        assert self.instance.run() == True

    def test_execute_actions(self):
        # it does nothing if the execution is not started
        assert (self.instance.execute_actions(), self.instance.scenarioState, self.instance.get_execution_duration()) == (False, "waiting", 0.0)

        assert self.instance.start_execution() == True
        assert (self.instance.scenarioIsRunning, self.instance.get_execution_duration() >= 0.0) == (True, True)
        assert self.instance.execute_actions() == True
        assert (self.instance.scenarioIsRunning, self.instance.scenarioState, self.instance.get_execution_duration()) == (False, "succeeded", 0.0)

    def test_scenario_manager(self):
        calls = []

        class Follower:
            """
                manager which only keeps the calls, one of its methods crashes and another one is missing
            """
            def on_scenario_started(self, scenario):
                calls.append("started")

            def on_action_ended(self, scenario, action, failures, duration):
                raise RuntimeError("error of the manager")

            def on_scenario_ended(self, scenario, state, failures, duration):
                calls.append((state, failures, scenario.scenarioIsRunning))

        self.instance.set_scenario_manager(Follower())
        assert self.instance.run() == True
        assert calls == ["started", ("succeeded", [], False)]
        assert self.instance.warn_manager("on_scenario_started") == True
        assert self.instance.warn_manager("on_action_ended", None, [], 0.0) == False

        self.instance.set_scenario_manager()
        assert (self.instance.warn_manager("on_scenario_started"), len(calls)) == (False, 3)

    def test_damaged_data(self):
        data = self.instance.to_dict()
        failure = {"actionUuid": "", "actionName": "", "targetUuid": "", "reason": ""}

        for key, value in [("scenarioState", "dancing"), ("scenarioExecutionsCount", -1), ("scenarioExecutionsCount", True), ("scenarioLastFailures", None), ("scenarioLastFailures", [{}]),
                           ("scenarioLastFailures", [1]), ("scenarioLastFailures", [{**failure, "reason": 1}]), ("scenarioLastExecutionDatetimeIsoFormat", "yesterday"), ("scenarioActions", None), ("scenarioActions", [{}])]:
            with self.assertRaises(Exception):
                Scenario.__init_from_dict__({**data, key: value})
            assert self.instance.from_dict({**data, key: value}) == False
            assert self.instance.to_dict() == data

        assert self.instance.from_dict({**data, "scenarioLastFailures": [failure]}) == True
        self.instance._scenarioLastExecutionDatetime = "yesterday"
        assert self.instance.check_execution_informations_conformity() == False

        # an action which can not be written: nothing is saved
        class UnwritableAction(ScenarioAction):
            def to_dict(self, excludeChecksum: bool = False):
                return {}

        assert Scenario(scenarioActions=[UnwritableAction()]).to_dict() == {}

    def test_triggers(self):
        first = ScenarioTrigger(scenarioTriggerName="first", readOnly=False)
        second = ScenarioTrigger(scenarioTriggerName="second", readOnly=False)
        self.instance.scenarioTriggers = [first]
        assert self.instance.scenarioTriggers == [first]
        assert self.instance.add_trigger(second) == self.instance.check_scenarioTriggers_conformity() == True
        assert (self.instance.get_trigger(second.uuid), self.instance.get_trigger("unknown")) == (second, None)

        # the same one two times, or something else
        for value in (first, None, self.actions[0]):
            assert self.instance.add_trigger(value) == False
        for value in ([first, first], [None], self.actions, None, "text"):
            with self.assertRaises(TypeError):
                self.instance.scenarioTriggers = value
            if value is not None:
                with self.assertRaises(TypeError):
                    Scenario(scenarioTriggers=value)

        # built again from its record
        other = Scenario(readOnly=False)
        assert other.from_dict(self.instance.to_dict()) == True
        assert [part.uuid for part in other.scenarioTriggers] == [first.uuid, second.uuid]
        for damagedValue in ([5], None):
            assert (other.from_dict({**self.instance.to_dict(), "scenarioTriggers": damagedValue}), len(other.scenarioTriggers)) == (False, 2)
        assert other.update({"scenarioTriggers": [first]}) == True
        assert other.scenarioTriggers == [first]

        assert self.instance.remove_trigger(first.uuid) == True
        assert (self.instance.remove_trigger(first.uuid), self.instance.scenarioTriggers) == (False, [second])

        # locked: the copies are locked too
        self.instance.lock()
        assert (self.instance.add_trigger(first), self.instance.remove_trigger(second.uuid), self.instance.scenarioTriggers[0].readOnly, second.readOnly) == (False, False, True, False)
        with self.assertRaises(PermissionError):
            self.instance.scenarioTriggers = []

        self.instance._scenarioTriggers = None
        assert self.instance.check_scenarioTriggers_conformity() == False

    def test_conditions(self):
        first = ScenarioCondition(scenarioConditionName="first", readOnly=False)
        second = ScenarioCondition(scenarioConditionName="second", readOnly=False)
        self.instance.scenarioConditions = [first]
        assert self.instance.scenarioConditions == [first]
        assert self.instance.add_condition(second) == self.instance.check_scenarioConditions_conformity() == True
        assert (self.instance.get_condition(second.uuid), self.instance.get_condition("unknown")) == (second, None)

        # the same one two times, or something else
        for value in (first, None, self.actions[0]):
            assert self.instance.add_condition(value) == False
        for value in ([first, first], [None], self.actions, None, "text"):
            with self.assertRaises(TypeError):
                self.instance.scenarioConditions = value
            if value is not None:
                with self.assertRaises(TypeError):
                    Scenario(scenarioConditions=value)

        # built again from its record
        other = Scenario(readOnly=False)
        assert other.from_dict(self.instance.to_dict()) == True
        assert [part.uuid for part in other.scenarioConditions] == [first.uuid, second.uuid]
        for damagedValue in ([5], None):
            assert (other.from_dict({**self.instance.to_dict(), "scenarioConditions": damagedValue}), len(other.scenarioConditions)) == (False, 2)
        assert other.update({"scenarioConditions": [first]}) == True
        assert other.scenarioConditions == [first]

        assert self.instance.remove_condition(first.uuid) == True
        assert (self.instance.remove_condition(first.uuid), self.instance.scenarioConditions) == (False, [second])

        # locked: the copies are locked too
        self.instance.lock()
        assert (self.instance.add_condition(first), self.instance.remove_condition(second.uuid), self.instance.scenarioConditions[0].readOnly, second.readOnly) == (False, False, True, False)
        with self.assertRaises(PermissionError):
            self.instance.scenarioConditions = []

        self.instance._scenarioConditions = None
        assert self.instance.check_scenarioConditions_conformity() == False

    def test_scenarioIsRestarted(self):
        assert (Scenario().scenarioIsRestarted, Scenario(scenarioIsRestarted=True).scenarioIsRestarted) == (False, True)
        self.instance.scenarioIsRestarted = True
        assert self.instance.scenarioIsRestarted == self.instance.check_scenarioIsRestarted_conformity() == self.instance.update({"scenarioIsRestarted": True}) == True

        for value in (1, "True", None):
            with self.assertRaises(TypeError):
                self.instance.scenarioIsRestarted = value
            with self.assertRaises(TypeError):
                Scenario(scenarioIsRestarted=value)

        self.instance._scenarioIsRestarted = 1
        assert (self.instance.check_scenarioIsRestarted_conformity(), self.instance.isConform) == (False, False)

        with self.assertRaises(PermissionError):
            Scenario().scenarioIsRestarted = True

    def test_old_record(self):
        # saved before the triggers and the conditions
        data = self.instance.to_dict()
        for key in ("scenarioTriggers", "scenarioConditions", "scenarioIsRestarted"):
            data.pop(key)

        other = Scenario(readOnly=False)
        assert other.from_dict(data) == True
        assert (other.scenarioTriggers, other.scenarioConditions, other.scenarioIsRestarted) == ([], [], False)

    def test_update(self):
        assert self.instance.update({"description": "new", "unknownKey": 1}) == True
        assert self.instance.description == "new"
        assert (self.instance.update({"unknownKey": 1}), self.instance.update(None)) == (False, False)

        self.instance.lock()
        assert self.instance.update({"description": "other"}) == False

    def test_from_dict(self):
        other = self.coreClass(readOnly=False)
        assert other.from_dict(self.instance.to_dict()) == True
        assert other.to_dict() == self.instance.to_dict()

        text = str(other)
        for data in ({}, None, {**self.instance.to_dict(), "id": "bad"}):
            assert other.from_dict(data) == False
            assert str(other) == text

        assert self.coreClass().from_dict(self.instance.to_dict()) == False