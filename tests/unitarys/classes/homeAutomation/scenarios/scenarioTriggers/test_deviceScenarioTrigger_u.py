"""extra import"""
import unittest

"""core imports"""
from classes.homeAutomation.scenarios.scenarioTriggers.deviceScenarioTrigger import *
from tests.commons.commonClassTests_u import *

class Test_deviceScenarioTrigger_u(CommonClassTests_u, unittest.TestCase):
    """
        testing class of the DeviceScenarioTrigger

            test list:
                creation
                deviceScenarioTriggerTargetType
                deviceScenarioTriggerTargetId
                deviceScenarioTriggerRole
                deviceScenarioTriggerValueKey
                deviceScenarioTriggerComparison
                deviceScenarioTriggerValueContent
                is_triggered without manager
                update and from_dict
    """

    coreClass = DeviceScenarioTrigger

    def setUp(self):
        self.instance = DeviceScenarioTrigger(deviceScenarioTriggerTargetId="uuid", deviceScenarioTriggerValueKey="detected", scenarioTriggerName="first", id=1, readOnly=False)

    def test_creation(self):
        default = DeviceScenarioTrigger()
        assert isinstance(self.instance, ScenarioTrigger)
        assert (default.deviceScenarioTriggerTargetType, default.deviceScenarioTriggerTargetId, default.deviceScenarioTriggerRole, default.deviceScenarioTriggerValueKey, default.deviceScenarioTriggerComparison, default.deviceScenarioTriggerValueContent) == ("device", "", "", "on", "equal", True)
        assert "deviceScenarioTriggerValueKey: detected" in str(self.instance)
        assert self.instance.get_hidden_attributes_names() == ["deviceScenarioTriggerValueContent"]

    def test_deviceScenarioTriggerTargetType(self):
        self.instance.deviceScenarioTriggerTargetType = "place"
        assert self.instance.deviceScenarioTriggerTargetType == "place"
        assert self.instance.check_deviceScenarioTriggerTargetType_conformity() == True
        assert self.instance.update({"deviceScenarioTriggerTargetType": "place"}) == True

        for value in ["house", "", 1, None]:
            with self.assertRaises(TypeError):
                self.instance.deviceScenarioTriggerTargetType = value
            with self.assertRaises(TypeError):
                type(self.instance)(deviceScenarioTriggerTargetType=value)

        self.instance._deviceScenarioTriggerTargetType = ["house", "", 1, None][0]
        assert self.instance.check_deviceScenarioTriggerTargetType_conformity() == False
        assert (self.instance.isConform, self.instance.to_dict(), str(self.instance)) == (False, {}, NOT_CONFORM_TEXT)

        locked = type(self.instance)()
        with self.assertRaises(PermissionError):
            locked.deviceScenarioTriggerTargetType = "place"

    def test_deviceScenarioTriggerTargetId(self):
        self.instance.deviceScenarioTriggerTargetId = "corridor"
        assert self.instance.deviceScenarioTriggerTargetId == "corridor"
        assert self.instance.check_deviceScenarioTriggerTargetId_conformity() == True
        assert self.instance.update({"deviceScenarioTriggerTargetId": "corridor"}) == True

        for value in ["line\nbreak", " space", "a" * 101, 1, None]:
            with self.assertRaises(TypeError):
                self.instance.deviceScenarioTriggerTargetId = value
            with self.assertRaises(TypeError):
                type(self.instance)(deviceScenarioTriggerTargetId=value)

        self.instance._deviceScenarioTriggerTargetId = ["line\nbreak", " space", "a" * 101, 1, None][0]
        assert self.instance.check_deviceScenarioTriggerTargetId_conformity() == False
        assert (self.instance.isConform, self.instance.to_dict(), str(self.instance)) == (False, {}, NOT_CONFORM_TEXT)

        locked = type(self.instance)()
        with self.assertRaises(PermissionError):
            locked.deviceScenarioTriggerTargetId = "corridor"

    def test_deviceScenarioTriggerRole(self):
        self.instance.deviceScenarioTriggerRole = "lighting"
        assert self.instance.deviceScenarioTriggerRole == "lighting"
        assert self.instance.check_deviceScenarioTriggerRole_conformity() == True
        assert self.instance.update({"deviceScenarioTriggerRole": "lighting"}) == True

        for value in ["line\nbreak", " space", "a" * 101, 1, None]:
            with self.assertRaises(TypeError):
                self.instance.deviceScenarioTriggerRole = value
            with self.assertRaises(TypeError):
                type(self.instance)(deviceScenarioTriggerRole=value)

        self.instance._deviceScenarioTriggerRole = ["line\nbreak", " space", "a" * 101, 1, None][0]
        assert self.instance.check_deviceScenarioTriggerRole_conformity() == False
        assert (self.instance.isConform, self.instance.to_dict(), str(self.instance)) == (False, {}, NOT_CONFORM_TEXT)

        locked = type(self.instance)()
        with self.assertRaises(PermissionError):
            locked.deviceScenarioTriggerRole = "lighting"

    def test_deviceScenarioTriggerValueKey(self):
        self.instance.deviceScenarioTriggerValueKey = "measure"
        assert self.instance.deviceScenarioTriggerValueKey == "measure"
        assert self.instance.check_deviceScenarioTriggerValueKey_conformity() == True
        assert self.instance.update({"deviceScenarioTriggerValueKey": "measure"}) == True

        for value in ["", " space", 1, None]:
            with self.assertRaises(TypeError):
                self.instance.deviceScenarioTriggerValueKey = value
            with self.assertRaises(TypeError):
                type(self.instance)(deviceScenarioTriggerValueKey=value)

        self.instance._deviceScenarioTriggerValueKey = ["", " space", 1, None][0]
        assert self.instance.check_deviceScenarioTriggerValueKey_conformity() == False
        assert (self.instance.isConform, self.instance.to_dict(), str(self.instance)) == (False, {}, NOT_CONFORM_TEXT)

        locked = type(self.instance)()
        with self.assertRaises(PermissionError):
            locked.deviceScenarioTriggerValueKey = "measure"

    def test_deviceScenarioTriggerComparison(self):
        self.instance.deviceScenarioTriggerComparison = "higher"
        assert self.instance.deviceScenarioTriggerComparison == "higher"
        assert self.instance.check_deviceScenarioTriggerComparison_conformity() == True
        assert self.instance.update({"deviceScenarioTriggerComparison": "higher"}) == True

        for value in ["bigger", "", 1, None]:
            with self.assertRaises(TypeError):
                self.instance.deviceScenarioTriggerComparison = value
            with self.assertRaises(TypeError):
                type(self.instance)(deviceScenarioTriggerComparison=value)

        self.instance._deviceScenarioTriggerComparison = ["bigger", "", 1, None][0]
        assert self.instance.check_deviceScenarioTriggerComparison_conformity() == False
        assert (self.instance.isConform, self.instance.to_dict(), str(self.instance)) == (False, {}, NOT_CONFORM_TEXT)

        locked = type(self.instance)()
        with self.assertRaises(PermissionError):
            locked.deviceScenarioTriggerComparison = "higher"

    def test_deviceScenarioTriggerValueContent(self):
        self.instance.deviceScenarioTriggerValueContent = 25.5
        assert self.instance.deviceScenarioTriggerValueContent == 25.5
        assert self.instance.check_deviceScenarioTriggerValueContent_conformity() == True
        assert self.instance.update({"deviceScenarioTriggerValueContent": 25.5}) == True

        for value in [None, [], {}, float("nan")]:
            with self.assertRaises(TypeError):
                self.instance.deviceScenarioTriggerValueContent = value
            with self.assertRaises(TypeError):
                type(self.instance)(deviceScenarioTriggerValueContent=value)

        self.instance._deviceScenarioTriggerValueContent = [None, [], {}, float("nan")][0]
        assert self.instance.check_deviceScenarioTriggerValueContent_conformity() == False
        assert (self.instance.isConform, self.instance.to_dict(), str(self.instance)) == (False, {}, NOT_CONFORM_TEXT)

        locked = type(self.instance)()
        with self.assertRaises(PermissionError):
            locked.deviceScenarioTriggerValueContent = 25.5

    def test_is_triggered(self):
        # without manager of devices, nothing is known. The other cases: see the functional tests
        assert self.instance.is_triggered(None, {}) == False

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