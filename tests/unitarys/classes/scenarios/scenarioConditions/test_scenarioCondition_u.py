"""extra import"""
import unittest

"""core imports"""
from classes.scenarios.scenarioConditions.scenarioCondition import *
from tests.commons.commonClassTests_u import *

class Test_scenarioCondition_u(CommonClassTests_u, unittest.TestCase):
    """
        testing class of the ScenarioCondition

            test list:
                creation
                scenarioConditionName
                is_fulfilled of the mother
                update and from_dict
    """

    coreClass = ScenarioCondition

    def setUp(self):
        self.instance = ScenarioCondition(scenarioConditionName="first", id=1, readOnly=False)

    def test_creation(self):
        assert isinstance(self.instance, MainClass)
        assert (self.instance.className, self.instance.isConform, ScenarioCondition().scenarioConditionName) == ("ScenarioCondition", True, "")
        assert "scenarioConditionName: first" in str(self.instance)

    def test_scenarioConditionName(self):
        self.instance.scenarioConditionName = "motion"
        assert self.instance.scenarioConditionName == "motion"
        assert self.instance.check_scenarioConditionName_conformity() == True
        assert self.instance.update({"scenarioConditionName": "motion"}) == True

        for value in ["line\nbreak", " space", "a" * 101, 1, None]:
            with self.assertRaises(TypeError):
                self.instance.scenarioConditionName = value
            with self.assertRaises(TypeError):
                type(self.instance)(scenarioConditionName=value)

        self.instance._scenarioConditionName = ["line\nbreak", " space", "a" * 101, 1, None][0]
        assert self.instance.check_scenarioConditionName_conformity() == False
        assert (self.instance.isConform, self.instance.to_dict(), str(self.instance)) == (False, {}, NOT_CONFORM_TEXT)

        locked = type(self.instance)()
        with self.assertRaises(PermissionError):
            locked.scenarioConditionName = "motion"

    def test_is_fulfilled(self):
        # the mother knows nothing: a disabled mod never launches a scenario
        assert self.instance.is_fulfilled(None, None) == False
        assert self.instance.get_hidden_attributes_names() == []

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