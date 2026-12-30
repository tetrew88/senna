"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceStateEvents.homeAutomationDeviceUnlocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceUnlocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceUnlocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceUnlocked
    target = HomeAutomationDeviceTarget()
