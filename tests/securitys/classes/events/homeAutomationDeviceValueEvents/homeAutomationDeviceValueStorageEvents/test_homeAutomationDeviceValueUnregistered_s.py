"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueStorageEvents.homeAutomationDeviceValueUnregistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceValueUnregistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceValueUnregistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceValueUnregistered
    target = HomeAutomationDeviceValueTarget()
