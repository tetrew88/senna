"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceComparisonEvents.homeAutomationDeviceComparisonEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceComparisonEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceComparisonEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceComparisonEvent
    target = HomeAutomationDeviceTarget()
