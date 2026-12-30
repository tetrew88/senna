"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceComparisonErrors.failedCheckHomeAutomationDeviceEquality import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckHomeAutomationDeviceEquality_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckHomeAutomationDeviceEquality

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckHomeAutomationDeviceEquality
    target = HomeAutomationDeviceTarget()
