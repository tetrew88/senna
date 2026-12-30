"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceComparisonErrors.failedCheckHomeAutomationDeviceDiff import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckHomeAutomationDeviceDiff_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckHomeAutomationDeviceDiff

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckHomeAutomationDeviceDiff
    target = HomeAutomationDeviceTarget()
