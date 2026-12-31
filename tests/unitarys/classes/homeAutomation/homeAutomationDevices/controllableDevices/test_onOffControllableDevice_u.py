"""extra import"""
import unittest

"""core imports"""
from classes.homeAutomation.homeAutomationDevices.controllableDevices.onOffControllableDevice import *
from classes.homeAutomation.homeAutomationDevices.controllableDevices.controllableDevice import ControllableDevice
from tests.commons.commonDeviceTests_u import *

class Test_onOffControllableDevice_u(CommonDeviceTests_u, unittest.TestCase):
    """
        testing class of the OnOffControllableDevice

            heritage:
                CommonDeviceTests_u

            test list (in addition to the inherited tests):
                on off
                toggle
                without value
                locked device
                state events
    """

    coreClass = OnOffControllableDevice
    mothers = (ControllableDevice,)
    valuesKeys = ["on"]

    def test_on_off(self):
        device = self.coreClass(readOnly=False)
        assert device.is_on() == False
        assert device.turn_on() == True
        # only asked: the device did not answer yet
        assert (device.is_on(), device.has_waiting_order()) == (False, True)
        device.confirm_value("on", True)
        assert (device.is_on(), device.has_waiting_order()) == (True, False)
        assert device.turn_off() == device.confirm_value("on", False) == True
        assert device.is_on() == False

    def test_toggle(self):
        device = self.coreClass(readOnly=False)
        # unknown state: the device is turned on
        assert device.toggle() == True
        assert device.get_value("on").homeAutomationDeviceValueRequested == True
        # pressed again before the answer
        assert device.toggle() == True
        assert device.get_value("on").homeAutomationDeviceValueRequested == False
        device.confirm_value("on", False)
        device.confirm_value("on", True)
        assert device.toggle() == True
        assert device.get_value("on").homeAutomationDeviceValueRequested == False

    def test_without_value(self):
        device = self.coreClass(readOnly=False)
        device.remove_value("on")
        assert device.is_on() == device.turn_on() == device.turn_off() == device.toggle() == False

    def test_locked_device(self):
        device = self.coreClass()
        assert device.turn_on() == device.turn_off() == device.toggle() == False

    def test_state_events(self):
        for key, oldContent, newContent, events in [("on", None, True, ["turnedOn"]), ("on", False, True, ["turnedOn"]), ("on", True, False, ["turnedOff"]), ("on", None, False, []), ("other", False, True, [])]:
            assert self.instance.get_state_events(key, oldContent, newContent) == events
