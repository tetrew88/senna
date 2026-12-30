"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueSerializationEvents.homeAutomationDeviceValueSerializationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceValueSerializationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceValueSerializationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceValueSerializationEvent
    target = HomeAutomationDeviceValueTarget()
