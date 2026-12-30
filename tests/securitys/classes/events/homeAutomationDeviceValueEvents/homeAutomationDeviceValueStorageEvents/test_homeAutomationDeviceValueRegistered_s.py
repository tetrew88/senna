"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueStorageEvents.homeAutomationDeviceValueRegistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceValueRegistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceValueRegistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceValueRegistered
    target = HomeAutomationDeviceValueTarget()
