"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueComparisonEvents.homeAutomationDeviceValueComparisonEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceValueComparisonEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceValueComparisonEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceValueComparisonEvent
    target = HomeAutomationDeviceValueTarget()
