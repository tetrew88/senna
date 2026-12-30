"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceOperationEvents.homeAutomationDeviceDetectionStarted import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceDetectionStarted_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceDetectionStarted

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceDetectionStarted
    target = HomeAutomationDeviceTarget()
