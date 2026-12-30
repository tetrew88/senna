"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceStorageEvents.homeAutomationDeviceStorageEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceStorageEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceStorageEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceStorageEvent
    target = HomeAutomationDeviceTarget()
