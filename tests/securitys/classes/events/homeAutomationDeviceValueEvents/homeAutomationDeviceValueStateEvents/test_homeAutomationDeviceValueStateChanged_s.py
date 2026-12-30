"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueStateEvents.homeAutomationDeviceValueStateChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceValueStateChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceValueStateChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceValueStateChanged
    target = HomeAutomationDeviceValueTarget()
