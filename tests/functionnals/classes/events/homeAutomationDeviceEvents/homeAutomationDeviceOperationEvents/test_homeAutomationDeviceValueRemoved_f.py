"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceOperationEvents.homeAutomationDeviceValueRemoved import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceValueRemoved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceValueRemoved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceValueRemoved
    target = HomeAutomationDeviceTarget()
