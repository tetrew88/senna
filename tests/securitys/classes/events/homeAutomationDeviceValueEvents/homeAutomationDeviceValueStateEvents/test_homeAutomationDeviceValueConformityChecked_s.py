"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueStateEvents.homeAutomationDeviceValueConformityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceValueConformityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceValueConformityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceValueConformityChecked
    target = HomeAutomationDeviceValueTarget()
