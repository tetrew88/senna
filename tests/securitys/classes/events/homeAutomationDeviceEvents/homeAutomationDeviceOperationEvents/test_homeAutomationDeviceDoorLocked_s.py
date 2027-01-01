"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceOperationEvents.homeAutomationDeviceDoorLocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceDoorLocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceDoorLocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceDoorLocked
    target = HomeAutomationDeviceTarget()
