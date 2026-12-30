"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueComparisonErrors.failedCheckHomeAutomationDeviceValueDiff import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckHomeAutomationDeviceValueDiff_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckHomeAutomationDeviceValueDiff

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckHomeAutomationDeviceValueDiff
    target = HomeAutomationDeviceValueTarget()
