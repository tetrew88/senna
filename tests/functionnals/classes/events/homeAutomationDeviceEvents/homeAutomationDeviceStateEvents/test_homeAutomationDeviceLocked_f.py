"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceStateEvents.homeAutomationDeviceLocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceLocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceLocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceLocked
    target = HomeAutomationDeviceTarget()
