"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueComparisonErrors.homeAutomationDeviceValueComparisonError import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceValueComparisonError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceValueComparisonError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceValueComparisonError
    target = HomeAutomationDeviceValueTarget()
