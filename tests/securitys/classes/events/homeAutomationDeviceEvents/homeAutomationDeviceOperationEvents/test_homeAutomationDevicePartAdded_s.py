"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceOperationEvents.homeAutomationDevicePartAdded import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDevicePartAdded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDevicePartAdded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDevicePartAdded
    target = HomeAutomationDeviceTarget()
