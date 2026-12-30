"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceOperationEvents.homeAutomationDeviceDetectionEnded import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceDetectionEnded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceDetectionEnded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceDetectionEnded
    target = HomeAutomationDeviceTarget()
