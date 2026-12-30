"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueAccessEvents.homeAutomationDeviceValueInspected import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceValueInspected_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceValueInspected

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceValueInspected
    target = HomeAutomationDeviceValueTarget()
