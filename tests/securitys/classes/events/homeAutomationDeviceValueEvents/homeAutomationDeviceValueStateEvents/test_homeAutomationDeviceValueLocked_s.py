"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueStateEvents.homeAutomationDeviceValueLocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceValueLocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceValueLocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceValueLocked
    target = HomeAutomationDeviceValueTarget()
