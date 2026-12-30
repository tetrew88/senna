"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueComparisonEvents.homeAutomationDeviceValueEqualityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceValueEqualityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceValueEqualityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceValueEqualityChecked
    target = HomeAutomationDeviceValueTarget()
