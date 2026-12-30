"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceStorageEvents.homeAutomationDeviceUnregistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceUnregistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceUnregistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceUnregistered
    target = HomeAutomationDeviceTarget()
