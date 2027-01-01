"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceOperationEvents.homeAutomationDeviceDoorUnlocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceDoorUnlocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceDoorUnlocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceDoorUnlocked
    target = HomeAutomationDeviceTarget()
