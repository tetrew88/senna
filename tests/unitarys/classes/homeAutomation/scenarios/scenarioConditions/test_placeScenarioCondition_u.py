"""extra import"""
import unittest

"""core imports"""
from classes.homeAutomation.scenarios.scenarioConditions.placeScenarioCondition import *
from tests.commons.commonClassTests_u import *

class Test_placeScenarioCondition_u(CommonClassTests_u, unittest.TestCase):
    """
        testing class of the PlaceScenarioCondition

            test list:
                creation
                placeScenarioConditionPlaceId
                placeScenarioConditionValueType
                placeScenarioConditionComparison
                placeScenarioConditionValueContent
                is_fulfilled without manager
                update and from_dict
    """

    coreClass = PlaceScenarioCondition

    def setUp(self):
        self.instance = PlaceScenarioCondition(placeScenarioConditionPlaceId="kitchenId", placeScenarioConditionValueContent=19, scenarioConditionName="cold", id=1, readOnly=False)

    def test_creation(self):
        default = PlaceScenarioCondition()
        assert isinstance(self.instance, ScenarioCondition)
        assert (default.placeScenarioConditionPlaceId, default.placeScenarioConditionValueType, default.placeScenarioConditionComparison, default.placeScenarioConditionValueContent) == ("", "temperature", "lower", 0)
        assert "placeScenarioConditionPlaceId: kitchenId" in str(self.instance)

    def test_placeScenarioConditionPlaceId(self):
        self.instance.placeScenarioConditionPlaceId = "corridor"
        assert self.instance.placeScenarioConditionPlaceId == "corridor"
        assert self.instance.check_placeScenarioConditionPlaceId_conformity() == True
        assert self.instance.update({"placeScenarioConditionPlaceId": "corridor"}) == True

        for value in ["line\nbreak", " space", "a" * 101, 1, None]:
            with self.assertRaises(TypeError):
                self.instance.placeScenarioConditionPlaceId = value
            with self.assertRaises(TypeError):
                type(self.instance)(placeScenarioConditionPlaceId=value)

        self.instance._placeScenarioConditionPlaceId = ["line\nbreak", " space", "a" * 101, 1, None][0]
        assert self.instance.check_placeScenarioConditionPlaceId_conformity() == False
        assert (self.instance.isConform, self.instance.to_dict(), str(self.instance)) == (False, {}, NOT_CONFORM_TEXT)

        locked = type(self.instance)()
        with self.assertRaises(PermissionError):
            locked.placeScenarioConditionPlaceId = "corridor"

    def test_placeScenarioConditionValueType(self):
        self.instance.placeScenarioConditionValueType = "humidity"
        assert self.instance.placeScenarioConditionValueType == "humidity"
        assert self.instance.check_placeScenarioConditionValueType_conformity() == True
        assert self.instance.update({"placeScenarioConditionValueType": "humidity"}) == True

        for value in ["", " space", 1, None]:
            with self.assertRaises(TypeError):
                self.instance.placeScenarioConditionValueType = value
            with self.assertRaises(TypeError):
                type(self.instance)(placeScenarioConditionValueType=value)

        self.instance._placeScenarioConditionValueType = ["", " space", 1, None][0]
        assert self.instance.check_placeScenarioConditionValueType_conformity() == False
        assert (self.instance.isConform, self.instance.to_dict(), str(self.instance)) == (False, {}, NOT_CONFORM_TEXT)

        locked = type(self.instance)()
        with self.assertRaises(PermissionError):
            locked.placeScenarioConditionValueType = "humidity"

    def test_placeScenarioConditionComparison(self):
        self.instance.placeScenarioConditionComparison = "higher"
        assert self.instance.placeScenarioConditionComparison == "higher"
        assert self.instance.check_placeScenarioConditionComparison_conformity() == True
        assert self.instance.update({"placeScenarioConditionComparison": "higher"}) == True

        for value in ["bigger", "any", "", 1, None]:
            with self.assertRaises(TypeError):
                self.instance.placeScenarioConditionComparison = value
            with self.assertRaises(TypeError):
                type(self.instance)(placeScenarioConditionComparison=value)

        self.instance._placeScenarioConditionComparison = ["bigger", "any", "", 1, None][0]
        assert self.instance.check_placeScenarioConditionComparison_conformity() == False
        assert (self.instance.isConform, self.instance.to_dict(), str(self.instance)) == (False, {}, NOT_CONFORM_TEXT)

        locked = type(self.instance)()
        with self.assertRaises(PermissionError):
            locked.placeScenarioConditionComparison = "higher"

    def test_placeScenarioConditionValueContent(self):
        self.instance.placeScenarioConditionValueContent = 19.5
        assert self.instance.placeScenarioConditionValueContent == 19.5
        assert self.instance.check_placeScenarioConditionValueContent_conformity() == True
        assert self.instance.update({"placeScenarioConditionValueContent": 19.5}) == True

        for value in [None, [], {}, float("nan")]:
            with self.assertRaises(TypeError):
                self.instance.placeScenarioConditionValueContent = value
            with self.assertRaises(TypeError):
                type(self.instance)(placeScenarioConditionValueContent=value)

        self.instance._placeScenarioConditionValueContent = [None, [], {}, float("nan")][0]
        assert self.instance.check_placeScenarioConditionValueContent_conformity() == False
        assert (self.instance.isConform, self.instance.to_dict(), str(self.instance)) == (False, {}, NOT_CONFORM_TEXT)

        locked = type(self.instance)()
        with self.assertRaises(PermissionError):
            locked.placeScenarioConditionValueContent = 19.5

    def test_is_fulfilled(self):
        # without manager of devices, nothing is known. The other cases: see the functional tests
        assert self.instance.is_fulfilled(None, {}) == False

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