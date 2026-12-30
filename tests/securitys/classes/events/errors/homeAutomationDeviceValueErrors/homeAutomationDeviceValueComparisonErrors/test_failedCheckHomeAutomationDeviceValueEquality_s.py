"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueComparisonErrors.failedCheckHomeAutomationDeviceValueEquality import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckHomeAutomationDeviceValueEquality_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckHomeAutomationDeviceValueEquality

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckHomeAutomationDeviceValueEquality
    target = HomeAutomationDeviceValueTarget()
