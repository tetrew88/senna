"""extra import"""
import unittest

"""core imports"""
from classes.homeAutomation.homeAutomationDevices.actuators.switches.switch import *
from classes.homeAutomation.homeAutomationDevices.actuators.actuator import Actuator
from classes.homeAutomation.homeAutomationDevices.actuators.onOffActuator import OnOffActuator
from tests.commons.commonDeviceTests_u import *

class Test_switch_u(CommonDeviceTests_u, unittest.TestCase):
    """
        testing class of the Switch

            heritage:
                CommonDeviceTests_u

            test list (in addition to the inherited tests):
                on off
    """

    coreClass = Switch
    mothers = (Actuator, OnOffActuator,)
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
