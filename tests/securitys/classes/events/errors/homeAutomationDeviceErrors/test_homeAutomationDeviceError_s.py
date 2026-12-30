"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceError import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceError
    target = HomeAutomationDeviceTarget()
