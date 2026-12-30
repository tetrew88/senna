"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceOperationEvents.homeAutomationDeviceOperationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceOperationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceOperationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceOperationEvent
    target = HomeAutomationDeviceTarget()
