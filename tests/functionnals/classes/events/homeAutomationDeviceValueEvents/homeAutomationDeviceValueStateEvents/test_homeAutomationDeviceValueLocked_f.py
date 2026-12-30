"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueStateEvents.homeAutomationDeviceValueLocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceValueLocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceValueLocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceValueLocked
    target = HomeAutomationDeviceValueTarget()
