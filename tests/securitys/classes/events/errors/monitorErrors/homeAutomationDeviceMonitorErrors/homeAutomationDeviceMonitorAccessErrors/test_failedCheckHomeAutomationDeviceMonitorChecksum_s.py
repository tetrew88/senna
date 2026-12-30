"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.homeAutomationDeviceMonitorErrors.homeAutomationDeviceMonitorAccessErrors.failedCheckHomeAutomationDeviceMonitorChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckHomeAutomationDeviceMonitorChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckHomeAutomationDeviceMonitorChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckHomeAutomationDeviceMonitorChecksum
    target = HomeAutomationDeviceMonitorTarget()
