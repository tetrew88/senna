"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueComparisonErrors.homeAutomationDeviceValueComparisonError import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceValueComparisonError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceValueComparisonError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceValueComparisonError
    target = HomeAutomationDeviceValueTarget()
