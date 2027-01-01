"""extra import"""
import unittest

"""core imports"""
from classes.scenarios.scenario import Scenario
from classes.homeAutomation.scenarios.scenarioActions.deviceScenarioAction import *
from tests.commons.commonClassTests_u import *
from tests.commons.testHelpers.testDevices import *

class Test_deviceScenarioAction_u(DevicesTests, CommonClassTests_u, unittest.TestCase):
    """
        testing class of the DeviceScenarioAction

            test list:
                creation
                each attribute
                target devices
                execute
                update and from_dict
                needed rights
    """

    coreClass = DeviceScenarioAction

    def setUp(self):
        DevicesTests.setUp(self)
        self.instance = DeviceScenarioAction(deviceScenarioActionTargetType="place", deviceScenarioActionTargetId="kitchen", deviceScenarioActionValueKey="brightness", deviceScenarioActionValueContent=20, scenarioActionName="lights", id=1, readOnly=False)
        self.scenario = Scenario(readOnly=False)

    def test_creation(self):
        action = DeviceScenarioAction()
        assert isinstance(action, ScenarioAction)
        assert (action.deviceScenarioActionTargetType, action.deviceScenarioActionTargetId, action.deviceScenarioActionRole) == ("device", "", "lighting")
        assert (action.deviceScenarioActionValueKey, action.deviceScenarioActionValueContent, action.isConform) == ("on", True, True)
        assert "deviceScenarioActionTargetId: kitchen" in str(self.instance)

    def test_deviceScenarioActionTargetType(self):
        self.instance.deviceScenarioActionTargetType = "domicile"
        assert self.instance.deviceScenarioActionTargetType == "domicile"
        assert self.instance.check_deviceScenarioActionTargetType_conformity() == True
        assert self.instance.update({"deviceScenarioActionTargetType": "domicile"}) == True

        for value in ["house", "", None, 1]:
            with self.assertRaises(TypeError):
                self.instance.deviceScenarioActionTargetType = value
            with self.assertRaises(TypeError):
                type(self.instance)(deviceScenarioActionTargetType=value)

        self.instance._deviceScenarioActionTargetType = ["house", "", None, 1][0]
        assert self.instance.check_deviceScenarioActionTargetType_conformity() == False
        assert (self.instance.isConform, self.instance.to_dict(), str(self.instance)) == (False, {}, NOT_CONFORM_TEXT)

        locked = type(self.instance)()
        with self.assertRaises(PermissionError):
            locked.deviceScenarioActionTargetType = "domicile"

    def test_deviceScenarioActionTargetId(self):
        self.instance.deviceScenarioActionTargetId = "garage"
        assert self.instance.deviceScenarioActionTargetId == "garage"
        assert self.instance.check_deviceScenarioActionTargetId_conformity() == True
        assert self.instance.update({"deviceScenarioActionTargetId": "garage"}) == True

        for value in ["line\nbreak", " space", "a" * 101, 1, None]:
            with self.assertRaises(TypeError):
                self.instance.deviceScenarioActionTargetId = value
            with self.assertRaises(TypeError):
                type(self.instance)(deviceScenarioActionTargetId=value)

        self.instance._deviceScenarioActionTargetId = ["line\nbreak", " space", "a" * 101, 1, None][0]
        assert self.instance.check_deviceScenarioActionTargetId_conformity() == False
        assert (self.instance.isConform, self.instance.to_dict(), str(self.instance)) == (False, {}, NOT_CONFORM_TEXT)

        locked = type(self.instance)()
        with self.assertRaises(PermissionError):
            locked.deviceScenarioActionTargetId = "garage"

    def test_deviceScenarioActionRole(self):
        self.instance.deviceScenarioActionRole = "heating"
        assert self.instance.deviceScenarioActionRole == "heating"
        assert self.instance.check_deviceScenarioActionRole_conformity() == True
        assert self.instance.update({"deviceScenarioActionRole": "heating"}) == True

        for value in ["line\nbreak", " space", "a" * 101, 1, None]:
            with self.assertRaises(TypeError):
                self.instance.deviceScenarioActionRole = value
            with self.assertRaises(TypeError):
                type(self.instance)(deviceScenarioActionRole=value)

        self.instance._deviceScenarioActionRole = ["line\nbreak", " space", "a" * 101, 1, None][0]
        assert self.instance.check_deviceScenarioActionRole_conformity() == False
        assert (self.instance.isConform, self.instance.to_dict(), str(self.instance)) == (False, {}, NOT_CONFORM_TEXT)

        locked = type(self.instance)()
        with self.assertRaises(PermissionError):
            locked.deviceScenarioActionRole = "heating"

    def test_deviceScenarioActionValueKey(self):
        self.instance.deviceScenarioActionValueKey = "on"
        assert self.instance.deviceScenarioActionValueKey == "on"
        assert self.instance.check_deviceScenarioActionValueKey_conformity() == True
        assert self.instance.update({"deviceScenarioActionValueKey": "on"}) == True

        for value in ["", "a\nb", None, 1]:
            with self.assertRaises(TypeError):
                self.instance.deviceScenarioActionValueKey = value
            with self.assertRaises(TypeError):
                type(self.instance)(deviceScenarioActionValueKey=value)

        self.instance._deviceScenarioActionValueKey = ["", "a\nb", None, 1][0]
        assert self.instance.check_deviceScenarioActionValueKey_conformity() == False
        assert (self.instance.isConform, self.instance.to_dict(), str(self.instance)) == (False, {}, NOT_CONFORM_TEXT)

        locked = type(self.instance)()
        with self.assertRaises(PermissionError):
            locked.deviceScenarioActionValueKey = "on"

    def test_deviceScenarioActionValueContent(self):
        self.instance.deviceScenarioActionValueContent = "#ff8800"
        assert self.instance.deviceScenarioActionValueContent == "#ff8800"
        assert self.instance.check_deviceScenarioActionValueContent_conformity() == True
        assert self.instance.update({"deviceScenarioActionValueContent": "#ff8800"}) == True

        for value in [None, [], float("inf"), "a" * 1001]:
            with self.assertRaises(TypeError):
                self.instance.deviceScenarioActionValueContent = value
            with self.assertRaises(TypeError):
                type(self.instance)(deviceScenarioActionValueContent=value)

        self.instance._deviceScenarioActionValueContent = [None, [], float("inf"), "a" * 1001][0]
        assert self.instance.check_deviceScenarioActionValueContent_conformity() == False
        assert (self.instance.isConform, self.instance.to_dict(), str(self.instance)) == (False, {}, NOT_CONFORM_TEXT)

        locked = type(self.instance)()
        with self.assertRaises(PermissionError):
            locked.deviceScenarioActionValueContent = "#ff8800"

    def test_get_target_devices(self):
        manager = self.create_domicile()
        lamp, relay = self.lamp, self.relay

        for targetType, targetId, role, key, devices in [
                ("device", lamp.uuid, "", "brightness", [lamp]), ("device", relay.uuid, "lighting", "brightness", [relay]), ("device", "unknown", "", "on", []),
                ("place", "kitchen", "lighting", "brightness", [lamp]), ("place", "kitchen", "", "brightness", [lamp]), ("place", "kitchen", "heating", "brightness", []),
                ("place", "", "", "brightness", []), ("place", "entrance", "", "brightness", []), ("place", "entrance", "", "open", [relay]),
                ("place", "kitchen", "", "power", []), ("domicile", "", "", "brightness", [lamp]), ("domicile", "", "lighting", "open", []), ("domicile", "other", "", "brightness", [])]:
            action = DeviceScenarioAction(deviceScenarioActionTargetType=targetType, deviceScenarioActionTargetId=targetId, deviceScenarioActionRole=role, deviceScenarioActionValueKey=key)
            assert action.get_target_devices(manager) == devices, (targetType, targetId, role, key)

        # a disabled device is ignored
        lamp.disable()
        assert self.instance.get_target_devices(manager) == []

    def test_execute(self):
        manager = self.create_domicile()
        value = self.lamp.get_value("brightness")

        assert self.instance.execute(self.scenario, {HOME_AUTOMATION_DEVICE_MANAGER: manager}) == []
        assert value.homeAutomationDeviceValueRequested == 20

        self.instance.deviceScenarioActionValueContent = 500
        assert self.instance.execute(self.scenario, {HOME_AUTOMATION_DEVICE_MANAGER: manager}) == [{"targetUuid": self.lamp.uuid, "reason": "orderRefused"}]

        manager.set_device_unreachable(self.lamp.uuid)
        assert self.instance.execute(self.scenario, {HOME_AUTOMATION_DEVICE_MANAGER: manager}) == [{"targetUuid": self.lamp.uuid, "reason": "deviceNotReachable"}]

        self.instance.deviceScenarioActionTargetId = "garage"
        assert self.instance.execute(self.scenario, {HOME_AUTOMATION_DEVICE_MANAGER: manager}) == [{"targetUuid": "", "reason": "deviceNotFound"}]
        assert self.instance.execute(self.scenario, {}) == [{"targetUuid": "", "reason": "noDeviceManager"}]

    def test_execute_stopped(self):
        manager = self.create_domicile()
        self.scenario.get_stop_event().set()
        assert self.instance.execute(self.scenario, {HOME_AUTOMATION_DEVICE_MANAGER: manager}) == []
        assert self.lamp.get_value("brightness").homeAutomationDeviceValueRequested is None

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
        programManagers = {HOME_AUTOMATION_DEVICE_MANAGER: self.create_domicile()}

        def get_rights(targetType, targetId="", role=""):
            return DeviceScenarioAction(deviceScenarioActionTargetType=targetType, deviceScenarioActionTargetId=targetId, deviceScenarioActionRole=role).get_needed_rights(programManagers)

        assert get_rights("device", self.lamp.uuid) == ["controlLights"]
        assert get_rights("device", self.relay.uuid) == ["openDoors"]
        # place without device now: one can be added later
        assert get_rights("place", "garage", "lighting") == get_rights("place", "kitchen", "lighting") == ["controlLights"]
        assert get_rights("domicile", "", "doorOpening") == ["openDoors"]
        assert get_rights("domicile", "", "role of a mod")[-1] == "controlDevices"
        # everything can be touched, or nobody knows what is touched
        assert sorted(get_rights("domicile")) == sorted(get_rights("device", "unknown")) == sorted(DeviceScenarioAction().get_needed_rights({})) == sorted(USER_RIGHTS_OF_CONTROL)
