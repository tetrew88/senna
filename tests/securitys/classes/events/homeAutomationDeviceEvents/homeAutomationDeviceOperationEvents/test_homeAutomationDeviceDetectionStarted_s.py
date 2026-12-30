"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceOperationEvents.homeAutomationDeviceDetectionStarted import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceDetectionStarted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceDetectionStarted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceDetectionStarted
    target = HomeAutomationDeviceTarget()
