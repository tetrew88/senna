"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceStateEvents.homeAutomationDevicePriorityChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDevicePriorityChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDevicePriorityChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDevicePriorityChanged
    target = HomeAutomationDeviceTarget()
