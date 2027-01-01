"""extra import"""
import unittest

"""core imports"""
from classes.scenarios.scenarioActions.scenarioAction import *
from tests.commons.commonClassTests_u import *

class Test_scenarioAction_u(CommonClassTests_u, unittest.TestCase):
    """
        testing class of the ScenarioAction

            test list:
                creation
                scenarioActionName
                check_failures_conformity
                execute of the mother
                update and from_dict
                needed rights
    """

    coreClass = ScenarioAction

    def setUp(self):
        self.instance = ScenarioAction(scenarioActionName="lights", id=1, readOnly=False)

    def test_creation(self):
        assert isinstance(self.instance, MainClass)
        assert (self.instance.className, self.instance.isConform, ScenarioAction().scenarioActionName) == ("ScenarioAction", True, "")
        assert "scenarioActionName: lights" in str(self.instance)

    def test_scenarioActionName(self):
        self.instance.scenarioActionName = "kitchen"
        assert self.instance.scenarioActionName == "kitchen"
        assert self.instance.check_scenarioActionName_conformity() == True
        assert self.instance.update({"scenarioActionName": "kitchen"}) == True

        for value in ["line\nbreak", " space", "a" * 101, 1, None]:
            with self.assertRaises(TypeError):
                self.instance.scenarioActionName = value
            with self.assertRaises(TypeError):
                type(self.instance)(scenarioActionName=value)

        self.instance._scenarioActionName = ["line\nbreak", " space", "a" * 101, 1, None][0]
        assert self.instance.check_scenarioActionName_conformity() == False
        assert (self.instance.isConform, self.instance.to_dict(), str(self.instance)) == (False, {}, NOT_CONFORM_TEXT)

        locked = type(self.instance)()
        with self.assertRaises(PermissionError):
            locked.scenarioActionName = "kitchen"

    def test_check_failures_conformity(self):
        failure = ScenarioAction.create_failure("orderRefused", "uuid")
        assert failure == {"targetUuid": "uuid", "reason": "orderRefused"}

        for failures, answer in [([], True), ([failure, ScenarioAction.create_failure("reason")], True), (None, False), (failure, False), ([1], False), ([failure, {}], False),
                                 ([{**failure, "other": ""}], False), ([{**failure, "targetUuid": 1}], False), ([{**failure, "reason": ""}], False), ([{**failure, "reason": "a\nb"}], False)]:
            assert ScenarioAction.check_failures_conformity(failures) == answer, failures

    def test_execute(self):
        assert self.instance.execute(None, {}) == [{"targetUuid": "", "reason": "actionUnknown"}]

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

    def test_needed_rights(self):
        assert (self.instance.get_needed_rights({}), self.instance.get_launched_scenarios_ids()) == ([], [])
