"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceStorageEvents.homeAutomationDeviceSaved import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceSaved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceSaved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceSaved
    target = HomeAutomationDeviceTarget()
