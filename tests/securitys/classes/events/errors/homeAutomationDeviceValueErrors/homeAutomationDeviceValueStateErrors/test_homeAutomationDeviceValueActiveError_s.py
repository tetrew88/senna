"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueStateErrors.homeAutomationDeviceValueActiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceValueActiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceValueActiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceValueActiveError
    target = HomeAutomationDeviceValueTarget()
