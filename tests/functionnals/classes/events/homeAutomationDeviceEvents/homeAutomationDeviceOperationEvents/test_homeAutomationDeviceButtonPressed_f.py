"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceOperationEvents.homeAutomationDeviceButtonPressed import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceButtonPressed_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceButtonPressed

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceButtonPressed
    target = HomeAutomationDeviceTarget()
