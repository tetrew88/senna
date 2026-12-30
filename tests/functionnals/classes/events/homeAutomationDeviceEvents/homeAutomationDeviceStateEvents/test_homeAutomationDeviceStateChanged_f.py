"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceStateEvents.homeAutomationDeviceStateChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceStateChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceStateChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceStateChanged
    target = HomeAutomationDeviceTarget()
