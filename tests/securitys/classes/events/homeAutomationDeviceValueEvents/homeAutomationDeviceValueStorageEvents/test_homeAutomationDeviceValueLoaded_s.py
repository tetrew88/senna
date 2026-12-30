"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueStorageEvents.homeAutomationDeviceValueLoaded import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceValueLoaded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceValueLoaded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceValueLoaded
    target = HomeAutomationDeviceValueTarget()
