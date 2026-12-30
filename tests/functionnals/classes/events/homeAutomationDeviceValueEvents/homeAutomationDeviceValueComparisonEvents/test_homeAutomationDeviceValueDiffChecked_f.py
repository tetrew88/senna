"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueComparisonEvents.homeAutomationDeviceValueDiffChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceValueDiffChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceValueDiffChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceValueDiffChecked
    target = HomeAutomationDeviceValueTarget()
