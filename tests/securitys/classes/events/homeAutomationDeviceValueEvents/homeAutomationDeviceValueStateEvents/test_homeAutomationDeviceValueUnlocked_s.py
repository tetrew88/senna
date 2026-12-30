"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueStateEvents.homeAutomationDeviceValueUnlocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceValueUnlocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceValueUnlocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceValueUnlocked
    target = HomeAutomationDeviceValueTarget()
