"""extra import"""
import unittest

"""core imports"""
from classes.homeAutomation.scenarios.scenarioConditions.deviceScenarioCondition import *
from tests.commons.commonClassTests_u import *

class Test_deviceScenarioCondition_u(CommonClassTests_u, unittest.TestCase):
    """
        testing class of the DeviceScenarioCondition

            test list:
                creation
                deviceScenarioConditionTargetType
                deviceScenarioConditionTargetId
                deviceScenarioConditionRole
                deviceScenarioConditionValueKey
                deviceScenarioConditionComparison
                deviceScenarioConditionValueContent
                is_fulfilled without manager
                update and from_dict
    """

    coreClass = DeviceScenarioCondition

    def setUp(self):
        self.instance = DeviceScenarioCondition(deviceScenarioConditionTargetId="uuid", deviceScenarioConditionValueKey="detected", scenarioConditionName="first", id=1, readOnly=False)

    def test_creation(self):
        default = DeviceScenarioCondition()
        assert isinstance(self.instance, ScenarioCondition)
        assert (default.deviceScenarioConditionTargetType, default.deviceScenarioConditionTargetId, default.deviceScenarioConditionRole, default.deviceScenarioConditionValueKey, default.deviceScenarioConditionComparison, default.deviceScenarioConditionValueContent) == ("device", "", "", "on", "equal", True)
        assert "deviceScenarioConditionValueKey: detected" in str(self.instance)
        assert self.instance.get_hidden_attributes_names() == ["deviceScenarioConditionValueContent"]

    def test_deviceScenarioConditionTargetType(self):
        self.instance.deviceScenarioConditionTargetType = "place"
        assert self.instance.deviceScenarioConditionTargetType == "place"
        assert self.instance.check_deviceScenarioConditionTargetType_conformity() == True
        assert self.instance.update({"deviceScenarioConditionTargetType": "place"}) == True

        for value in ["house", "", 1, None]:
            with self.assertRaises(TypeError):
                self.instance.deviceScenarioConditionTargetType = value
            with self.assertRaises(TypeError):
                type(self.instance)(deviceScenarioConditionTargetType=value)

        self.instance._deviceScenarioConditionTargetType = ["house", "", 1, None][0]
        assert self.instance.check_deviceScenarioConditionTargetType_conformity() == False
        assert (self.instance.isConform, self.instance.to_dict(), str(self.instance)) == (False, {}, NOT_CONFORM_TEXT)

        locked = type(self.instance)()
        with self.assertRaises(PermissionError):
            locked.deviceScenarioConditionTargetType = "place"

    def test_deviceScenarioConditionTargetId(self):
        self.instance.deviceScenarioConditionTargetId = "corridor"
        assert self.instance.deviceScenarioConditionTargetId == "corridor"
        assert self.instance.check_deviceScenarioConditionTargetId_conformity() == True
        assert self.instance.update({"deviceScenarioConditionTargetId": "corridor"}) == True

        for value in ["line\nbreak", " space", "a" * 101, 1, None]:
            with self.assertRaises(TypeError):
                self.instance.deviceScenarioConditionTargetId = value
            with self.assertRaises(TypeError):
                type(self.instance)(deviceScenarioConditionTargetId=value)

        self.instance._deviceScenarioConditionTargetId = ["line\nbreak", " space", "a" * 101, 1, None][0]
        assert self.instance.check_deviceScenarioConditionTargetId_conformity() == False
        assert (self.instance.isConform, self.instance.to_dict(), str(self.instance)) == (False, {}, NOT_CONFORM_TEXT)

        locked = type(self.instance)()
        with self.assertRaises(PermissionError):
            locked.deviceScenarioConditionTargetId = "corridor"

    def test_deviceScenarioConditionRole(self):
        self.instance.deviceScenarioConditionRole = "lighting"
        assert self.instance.deviceScenarioConditionRole == "lighting"
        assert self.instance.check_deviceScenarioConditionRole_conformity() == True
        assert self.instance.update({"deviceScenarioConditionRole": "lighting"}) == True

        for value in ["line\nbreak", " space", "a" * 101, 1, None]:
            with self.assertRaises(TypeError):
                self.instance.deviceScenarioConditionRole = value
            with self.assertRaises(TypeError):
                type(self.instance)(deviceScenarioConditionRole=value)

        self.instance._deviceScenarioConditionRole = ["line\nbreak", " space", "a" * 101, 1, None][0]
        assert self.instance.check_deviceScenarioConditionRole_conformity() == False
        assert (self.instance.isConform, self.instance.to_dict(), str(self.instance)) == (False, {}, NOT_CONFORM_TEXT)

        locked = type(self.instance)()
        with self.assertRaises(PermissionError):
            locked.deviceScenarioConditionRole = "lighting"

    def test_deviceScenarioConditionValueKey(self):
        self.instance.deviceScenarioConditionValueKey = "measure"
        assert self.instance.deviceScenarioConditionValueKey == "measure"
        assert self.instance.check_deviceScenarioConditionValueKey_conformity() == True
        assert self.instance.update({"deviceScenarioConditionValueKey": "measure"}) == True

        for value in ["", " space", 1, None]:
            with self.assertRaises(TypeError):
                self.instance.deviceScenarioConditionValueKey = value
            with self.assertRaises(TypeError):
                type(self.instance)(deviceScenarioConditionValueKey=value)

        self.instance._deviceScenarioConditionValueKey = ["", " space", 1, None][0]
        assert self.instance.check_deviceScenarioConditionValueKey_conformity() == False
        assert (self.instance.isConform, self.instance.to_dict(), str(self.instance)) == (False, {}, NOT_CONFORM_TEXT)

        locked = type(self.instance)()
        with self.assertRaises(PermissionError):
            locked.deviceScenarioConditionValueKey = "measure"

    def test_deviceScenarioConditionComparison(self):
        self.instance.deviceScenarioConditionComparison = "higher"
        assert self.instance.deviceScenarioConditionComparison == "higher"
        assert self.instance.check_deviceScenarioConditionComparison_conformity() == True
        assert self.instance.update({"deviceScenarioConditionComparison": "higher"}) == True

        for value in ["bigger", "any", "", 1, None]:
            with self.assertRaises(TypeError):
                self.instance.deviceScenarioConditionComparison = value
            with self.assertRaises(TypeError):
                type(self.instance)(deviceScenarioConditionComparison=value)

        self.instance._deviceScenarioConditionComparison = ["bigger", "any", "", 1, None][0]
        assert self.instance.check_deviceScenarioConditionComparison_conformity() == False
        assert (self.instance.isConform, self.instance.to_dict(), str(self.instance)) == (False, {}, NOT_CONFORM_TEXT)

        locked = type(self.instance)()
        with self.assertRaises(PermissionError):
            locked.deviceScenarioConditionComparison = "higher"

    def test_deviceScenarioConditionValueContent(self):
        self.instance.deviceScenarioConditionValueContent = 25.5
        assert self.instance.deviceScenarioConditionValueContent == 25.5
        assert self.instance.check_deviceScenarioConditionValueContent_conformity() == True
        assert self.instance.update({"deviceScenarioConditionValueContent": 25.5}) == True

        for value in [None, [], {}, float("nan")]:
            with self.assertRaises(TypeError):
                self.instance.deviceScenarioConditionValueContent = value
            with self.assertRaises(TypeError):
                type(self.instance)(deviceScenarioConditionValueContent=value)

        self.instance._deviceScenarioConditionValueContent = [None, [], {}, float("nan")][0]
        assert self.instance.check_deviceScenarioConditionValueContent_conformity() == False
        assert (self.instance.isConform, self.instance.to_dict(), str(self.instance)) == (False, {}, NOT_CONFORM_TEXT)

        locked = type(self.instance)()
        with self.assertRaises(PermissionError):
            locked.deviceScenarioConditionValueContent = 25.5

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