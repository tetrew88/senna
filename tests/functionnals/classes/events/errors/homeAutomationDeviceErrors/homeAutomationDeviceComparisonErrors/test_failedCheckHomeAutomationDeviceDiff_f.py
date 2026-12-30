"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceComparisonErrors.failedCheckHomeAutomationDeviceDiff import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckHomeAutomationDeviceDiff_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckHomeAutomationDeviceDiff

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckHomeAutomationDeviceDiff
    target = HomeAutomationDeviceTarget()
