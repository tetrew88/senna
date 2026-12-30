"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueComparisonEvents.homeAutomationDeviceValueEqualityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceValueEqualityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceValueEqualityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceValueEqualityChecked
    target = HomeAutomationDeviceValueTarget()
