"""extra import"""
import unittest

"""core imports"""
from classes.homeAutomation.homeAutomationDevices.actuators.actuator import *
from classes.homeAutomation.homeAutomationDevices.homeAutomationDeviceValues.homeAutomationDeviceValue import HomeAutomationDeviceValue
from tests.commons.commonDeviceTests_u import *

class Test_actuator_u(CommonDeviceTests_u, unittest.TestCase):
    """
        testing class of the Actuator

            heritage:
                CommonDeviceTests_u

            test list (in addition to the inherited tests):
                orders
    """

    coreClass = Actuator

    def test_orders(self):
        device = Actuator(homeAutomationDeviceValues=[HomeAutomationDeviceValue(homeAutomationDeviceValueKey=key, homeAutomationDeviceValueIsWritable=True, readOnly=False) for key in ["first", "second"]], readOnly=False)
        assert (device.has_waiting_order(), device.cancel_orders()) == (False, False)
        assert device.request_value("first", 1) == device.request_value("second", 2) == True
        assert device.has_waiting_order() == True
        # all the orders are forgotten, not only the first one
        assert device.cancel_orders() == True
        assert (device.has_waiting_order(), device.cancel_orders()) == (False, False)
