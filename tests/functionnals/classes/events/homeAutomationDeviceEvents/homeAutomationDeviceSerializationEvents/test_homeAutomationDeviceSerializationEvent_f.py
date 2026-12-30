"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceSerializationEvents.homeAutomationDeviceSerializationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceSerializationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceSerializationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceSerializationEvent
    target = HomeAutomationDeviceTarget()
