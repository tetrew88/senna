"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceStorageEvents.homeAutomationDeviceRegistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceRegistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceRegistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceRegistered
    target = HomeAutomationDeviceTarget()
