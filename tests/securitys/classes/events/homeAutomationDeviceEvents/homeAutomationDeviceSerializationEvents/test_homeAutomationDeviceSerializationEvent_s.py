"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceSerializationEvents.homeAutomationDeviceSerializationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceSerializationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceSerializationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceSerializationEvent
    target = HomeAutomationDeviceTarget()
