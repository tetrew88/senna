"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceComparisonEvents.homeAutomationDeviceEqualityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceEqualityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceEqualityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceEqualityChecked
    target = HomeAutomationDeviceTarget()
