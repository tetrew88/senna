"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueStateEvents.homeAutomationDeviceValueUnlocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceValueUnlocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceValueUnlocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceValueUnlocked
    target = HomeAutomationDeviceValueTarget()
