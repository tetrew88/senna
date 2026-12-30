"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueComparisonEvents.homeAutomationDeviceValueComparisonEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceValueComparisonEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceValueComparisonEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceValueComparisonEvent
    target = HomeAutomationDeviceValueTarget()
