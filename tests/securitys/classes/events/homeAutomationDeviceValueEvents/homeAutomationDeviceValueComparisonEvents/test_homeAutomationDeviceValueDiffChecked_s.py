"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueComparisonEvents.homeAutomationDeviceValueDiffChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceValueDiffChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceValueDiffChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceValueDiffChecked
    target = HomeAutomationDeviceValueTarget()
