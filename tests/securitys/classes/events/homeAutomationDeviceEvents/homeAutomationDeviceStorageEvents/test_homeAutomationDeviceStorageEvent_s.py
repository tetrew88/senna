"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceStorageEvents.homeAutomationDeviceStorageEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceStorageEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceStorageEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceStorageEvent
    target = HomeAutomationDeviceTarget()
