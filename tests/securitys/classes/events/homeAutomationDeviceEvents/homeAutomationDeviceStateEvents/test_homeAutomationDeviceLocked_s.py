"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceStateEvents.homeAutomationDeviceLocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceLocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceLocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceLocked
    target = HomeAutomationDeviceTarget()
