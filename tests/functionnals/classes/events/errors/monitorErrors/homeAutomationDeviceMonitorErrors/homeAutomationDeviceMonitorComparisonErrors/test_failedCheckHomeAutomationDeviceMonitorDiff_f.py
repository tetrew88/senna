"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.homeAutomationDeviceMonitorErrors.homeAutomationDeviceMonitorComparisonErrors.failedCheckHomeAutomationDeviceMonitorDiff import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckHomeAutomationDeviceMonitorDiff_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckHomeAutomationDeviceMonitorDiff

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckHomeAutomationDeviceMonitorDiff
    target = HomeAutomationDeviceMonitorTarget()
