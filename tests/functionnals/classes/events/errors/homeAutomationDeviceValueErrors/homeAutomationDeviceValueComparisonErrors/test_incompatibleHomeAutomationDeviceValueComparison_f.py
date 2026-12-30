"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueComparisonErrors.incompatibleHomeAutomationDeviceValueComparison import *
from tests.commons.commonTargetEventTests_f import *

class Test_incompatibleHomeAutomationDeviceValueComparison_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the IncompatibleHomeAutomationDeviceValueComparison

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = IncompatibleHomeAutomationDeviceValueComparison
    target = HomeAutomationDeviceValueTarget()
