"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueStorageEvents.homeAutomationDeviceValueStorageEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceValueStorageEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceValueStorageEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceValueStorageEvent
    target = HomeAutomationDeviceValueTarget()
