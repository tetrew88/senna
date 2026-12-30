"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueComparisonErrors.failedCheckHomeAutomationDeviceValueDiff import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckHomeAutomationDeviceValueDiff_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckHomeAutomationDeviceValueDiff

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckHomeAutomationDeviceValueDiff
    target = HomeAutomationDeviceValueTarget()
