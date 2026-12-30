"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueAccessErrors.homeAutomationDeviceValueAccessError import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceValueAccessError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceValueAccessError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceValueAccessError
    target = HomeAutomationDeviceValueTarget()
