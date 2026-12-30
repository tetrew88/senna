"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceStorageEvents.homeAutomationDeviceLoaded import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceLoaded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceLoaded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceLoaded
    target = HomeAutomationDeviceTarget()
