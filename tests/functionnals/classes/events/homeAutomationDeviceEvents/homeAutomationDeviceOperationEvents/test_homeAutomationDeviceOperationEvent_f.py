"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceOperationEvents.homeAutomationDeviceOperationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceOperationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceOperationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceOperationEvent
    target = HomeAutomationDeviceTarget()
