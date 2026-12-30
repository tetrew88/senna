"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.homeAutomationDeviceMonitorErrors.homeAutomationDeviceMonitorComparisonErrors.failedCheckHomeAutomationDeviceMonitorEquality import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckHomeAutomationDeviceMonitorEquality_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckHomeAutomationDeviceMonitorEquality

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckHomeAutomationDeviceMonitorEquality
    target = HomeAutomationDeviceMonitorTarget()
