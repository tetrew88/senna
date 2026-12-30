"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceComparisonErrors.homeAutomationDeviceComparisonError import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceComparisonError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceComparisonError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceComparisonError
    target = HomeAutomationDeviceTarget()
