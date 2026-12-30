"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueAccessEvents.homeAutomationDeviceValueAccessEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceValueAccessEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceValueAccessEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceValueAccessEvent
    target = HomeAutomationDeviceValueTarget()
