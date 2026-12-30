"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueSerializationEvents.homeAutomationDeviceValueSerializationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceValueSerializationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceValueSerializationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceValueSerializationEvent
    target = HomeAutomationDeviceValueTarget()
