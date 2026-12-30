"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueStorageEvents.homeAutomationDeviceValueStorageEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceValueStorageEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceValueStorageEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceValueStorageEvent
    target = HomeAutomationDeviceValueTarget()
