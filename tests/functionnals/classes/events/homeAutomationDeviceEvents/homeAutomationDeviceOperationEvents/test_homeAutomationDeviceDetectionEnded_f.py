"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceOperationEvents.homeAutomationDeviceDetectionEnded import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceDetectionEnded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceDetectionEnded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceDetectionEnded
    target = HomeAutomationDeviceTarget()
