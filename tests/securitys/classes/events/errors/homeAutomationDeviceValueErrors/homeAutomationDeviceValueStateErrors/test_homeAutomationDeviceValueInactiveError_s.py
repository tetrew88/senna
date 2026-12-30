"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueStateErrors.homeAutomationDeviceValueInactiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceValueInactiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceValueInactiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceValueInactiveError
    target = HomeAutomationDeviceValueTarget()
