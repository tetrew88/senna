"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceStateEvents.homeAutomationDevicePriorityChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDevicePriorityChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDevicePriorityChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDevicePriorityChanged
    target = HomeAutomationDeviceTarget()
