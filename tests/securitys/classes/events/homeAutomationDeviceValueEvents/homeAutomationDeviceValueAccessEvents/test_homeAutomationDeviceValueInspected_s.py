"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueAccessEvents.homeAutomationDeviceValueInspected import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceValueInspected_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceValueInspected

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceValueInspected
    target = HomeAutomationDeviceValueTarget()
