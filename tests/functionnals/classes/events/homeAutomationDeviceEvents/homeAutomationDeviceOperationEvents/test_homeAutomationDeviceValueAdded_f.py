"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceOperationEvents.homeAutomationDeviceValueAdded import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceValueAdded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceValueAdded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceValueAdded
    target = HomeAutomationDeviceTarget()
