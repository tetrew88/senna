"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueStateEvents.homeAutomationDeviceValuePriorityChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceValuePriorityChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceValuePriorityChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceValuePriorityChanged
    target = HomeAutomationDeviceValueTarget()
