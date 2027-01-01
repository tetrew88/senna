"""extra import"""
import unittest

"""core imports"""
from classes.homeAutomation.homeAutomationDevices.controllableDevices.lockControllers.lockController import *
from classes.tools.homeAutomationTools.homeAutomationDeviceTool import HomeAutomationDeviceTool

class Test_lockController_s(unittest.TestCase):
    """
        security testing class of the LockController

            test list:
                a bad order is never kept
                a locked device does nothing
                a falsified data changes nothing
                the address is not in the text of the class
                an order is never saved
                the lock has its own role
    """

    def setUp(self):
        self.device = LockController(homeAutomationDeviceAddress="adresse-secrete", readOnly=False)

    def test_security_bad_order(self):
        for key, content in [("doorLocked", "False"), ("doorLocked", 0), ("jammed", False), ("on", True), ("unknown", True)]:
            assert self.device.request_value(key, content) == False
        assert self.device.get_waiting_values() == []

    def test_security_locked_device(self):
        self.device.lock()
        for value in self.device.homeAutomationDeviceValues:
            assert self.device.request_value(value.homeAutomationDeviceValueKey, True) == False
            assert self.device.remove_value(value.homeAutomationDeviceValueKey) == False
        assert self.device.get_waiting_values() == []

    def test_security_falsified_data(self):
        data = self.device.to_dict()

        for badData in [{"homeAutomationDeviceValues": "bad"}, {"homeAutomationDeviceValues": [{}]}, {"homeAutomationDeviceName": "a\nb"}]:
            assert self.device.from_dict(data | badData) == False
            assert self.device.to_dict() == data
            with self.assertRaises((TypeError, KeyError)):
                LockController.__init_from_dict__(data | badData)

    def test_security_address(self):
        assert "adresse-secrete" not in str(self.device)

    def test_security_saved_order(self):
        # an old order must not unlock the door after a restart
        assert self.device.unlock_door() == True
        savedDevice = HomeAutomationDeviceTool.build_device(HomeAutomationDeviceTool.get_device_record(self.device))
        assert (type(savedDevice), savedDevice.get_waiting_values()) == (LockController, [])

    def test_security_role(self):
        # an order given to the lights or to the relays of a place never unlocks the door
        assert self.device.homeAutomationDeviceRole == HOME_AUTOMATION_ROLE_LOCKING
        assert self.device.have_value("on") == False
