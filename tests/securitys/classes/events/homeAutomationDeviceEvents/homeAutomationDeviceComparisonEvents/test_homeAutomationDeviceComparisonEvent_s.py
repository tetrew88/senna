"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceComparisonEvents.homeAutomationDeviceComparisonEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceComparisonEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceComparisonEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceComparisonEvent
    target = HomeAutomationDeviceTarget()
