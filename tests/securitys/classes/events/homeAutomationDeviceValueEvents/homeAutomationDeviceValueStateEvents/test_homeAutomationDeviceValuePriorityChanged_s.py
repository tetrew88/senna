"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueStateEvents.homeAutomationDeviceValuePriorityChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceValuePriorityChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceValuePriorityChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceValuePriorityChanged
    target = HomeAutomationDeviceValueTarget()
