"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueStorageEvents.homeAutomationDeviceValueSaved import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceValueSaved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceValueSaved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceValueSaved
    target = HomeAutomationDeviceValueTarget()
