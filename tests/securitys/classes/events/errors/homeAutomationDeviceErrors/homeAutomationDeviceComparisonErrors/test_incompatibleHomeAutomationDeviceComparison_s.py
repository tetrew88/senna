"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceComparisonErrors.incompatibleHomeAutomationDeviceComparison import *
from tests.commons.commonTargetEventTests_s import *

class Test_incompatibleHomeAutomationDeviceComparison_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the IncompatibleHomeAutomationDeviceComparison

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = IncompatibleHomeAutomationDeviceComparison
    target = HomeAutomationDeviceTarget()
