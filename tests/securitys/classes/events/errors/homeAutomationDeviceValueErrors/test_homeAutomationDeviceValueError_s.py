"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueError import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceValueError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceValueError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceValueError
    target = HomeAutomationDeviceValueTarget()
