"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueComparisonErrors.incompatibleHomeAutomationDeviceValueComparison import *
from tests.commons.commonTargetEventTests_s import *

class Test_incompatibleHomeAutomationDeviceValueComparison_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the IncompatibleHomeAutomationDeviceValueComparison

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = IncompatibleHomeAutomationDeviceValueComparison
    target = HomeAutomationDeviceValueTarget()
