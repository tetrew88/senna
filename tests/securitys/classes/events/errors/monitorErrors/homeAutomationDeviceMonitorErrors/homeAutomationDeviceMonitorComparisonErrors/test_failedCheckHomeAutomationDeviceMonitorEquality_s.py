"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.homeAutomationDeviceMonitorErrors.homeAutomationDeviceMonitorComparisonErrors.failedCheckHomeAutomationDeviceMonitorEquality import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckHomeAutomationDeviceMonitorEquality_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckHomeAutomationDeviceMonitorEquality

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckHomeAutomationDeviceMonitorEquality
    target = HomeAutomationDeviceMonitorTarget()
