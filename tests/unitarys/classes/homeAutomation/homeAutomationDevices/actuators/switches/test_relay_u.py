"""extra import"""
import unittest

"""core imports"""
from classes.homeAutomation.homeAutomationDevices.actuators.switches.relay import *
from classes.homeAutomation.homeAutomationDevices.actuators.actuator import Actuator
from classes.homeAutomation.homeAutomationDevices.actuators.onOffActuator import OnOffActuator
from classes.homeAutomation.homeAutomationDevices.actuators.switches.switch import Switch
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
    mothers = (Actuator, OnOffActuator, Switch,)
    valuesKeys = ["on"]
    attributes = {"relayPulseDuration": (1.5, [-1, True, "1", None, float("nan"), float("inf")])}

    def test_pulse(self):
        assert (self.instance.has_pulse(), Relay().has_pulse()) == (True, False)
        self.instance.relayPulseDuration = 2
        assert type(self.instance.relayPulseDuration) is float
