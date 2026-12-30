"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceOperationEvents.homeAutomationDeviceValueAdded import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceValueAdded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceValueAdded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceValueAdded
    target = HomeAutomationDeviceTarget()
