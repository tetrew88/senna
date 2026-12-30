"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueStateEvents.homeAutomationDeviceValueDisabled import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceValueDisabled_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceValueDisabled

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceValueDisabled
    target = HomeAutomationDeviceValueTarget()
