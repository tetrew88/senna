"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceComparisonErrors.incompatibleHomeAutomationDeviceComparison import *
from tests.commons.commonTargetEventTests_f import *

class Test_incompatibleHomeAutomationDeviceComparison_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the IncompatibleHomeAutomationDeviceComparison

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = IncompatibleHomeAutomationDeviceComparison
    target = HomeAutomationDeviceTarget()
