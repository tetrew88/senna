"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueStateEvents.homeAutomationDeviceValueDisabled import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceValueDisabled_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceValueDisabled

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceValueDisabled
    target = HomeAutomationDeviceValueTarget()
