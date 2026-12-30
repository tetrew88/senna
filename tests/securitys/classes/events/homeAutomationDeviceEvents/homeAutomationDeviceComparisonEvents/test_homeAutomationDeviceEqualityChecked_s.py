"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceComparisonEvents.homeAutomationDeviceEqualityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceEqualityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceEqualityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceEqualityChecked
    target = HomeAutomationDeviceTarget()
