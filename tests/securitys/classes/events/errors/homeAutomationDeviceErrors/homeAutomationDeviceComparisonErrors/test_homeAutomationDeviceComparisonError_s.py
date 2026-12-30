"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceComparisonErrors.homeAutomationDeviceComparisonError import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceComparisonError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceComparisonError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceComparisonError
    target = HomeAutomationDeviceTarget()
