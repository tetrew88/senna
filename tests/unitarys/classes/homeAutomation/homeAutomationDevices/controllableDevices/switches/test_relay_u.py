"""extra import"""
import unittest

"""core imports"""
from classes.homeAutomation.homeAutomationDevices.controllableDevices.switches.relay import *
from classes.homeAutomation.homeAutomationDevices.controllableDevices.controllableDevice import ControllableDevice
from classes.homeAutomation.homeAutomationDevices.controllableDevices.onOffControllableDevice import OnOffControllableDevice
from classes.homeAutomation.homeAutomationDevices.controllableDevices.switches.switch import Switch
from tests.commons.commonDeviceTests_u import *

class Test_relay_u(CommonDeviceTests_u, unittest.TestCase):
    """
        testing class of the Relay

            heritage:
                CommonDeviceTests_u

            test list (in addition to the inherited tests):
                pulse
    """

    coreClass = Relay
    mothers = (ControllableDevice, OnOffControllableDevice, Switch,)
    valuesKeys = ["on"]
    attributes = {"relayPulseDuration": (1.5, [-1, True, "1", None, float("nan"), float("inf")])}

    def test_pulse(self):
        assert (self.instance.has_pulse(), Relay().has_pulse()) == (True, False)
        self.instance.relayPulseDuration = 2
        assert type(self.instance.relayPulseDuration) is float
