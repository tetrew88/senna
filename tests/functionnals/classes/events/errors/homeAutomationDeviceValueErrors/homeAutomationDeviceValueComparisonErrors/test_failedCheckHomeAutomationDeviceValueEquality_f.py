"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueComparisonErrors.failedCheckHomeAutomationDeviceValueEquality import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckHomeAutomationDeviceValueEquality_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckHomeAutomationDeviceValueEquality

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckHomeAutomationDeviceValueEquality
    target = HomeAutomationDeviceValueTarget()
