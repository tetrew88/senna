"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceComparisonErrors.failedCheckHomeAutomationDeviceEquality import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckHomeAutomationDeviceEquality_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckHomeAutomationDeviceEquality

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckHomeAutomationDeviceEquality
    target = HomeAutomationDeviceTarget()
