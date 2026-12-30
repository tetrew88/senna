"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.homeAutomationDeviceMonitorErrors.homeAutomationDeviceMonitorAccessErrors.failedCheckHomeAutomationDeviceMonitorChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckHomeAutomationDeviceMonitorChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckHomeAutomationDeviceMonitorChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckHomeAutomationDeviceMonitorChecksum
    target = HomeAutomationDeviceMonitorTarget()
