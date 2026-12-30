"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.homeAutomationDeviceMonitorErrors.homeAutomationDeviceMonitorOperationErrors.failedCheckHomeAutomationDevices import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckHomeAutomationDevices_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckHomeAutomationDevices

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckHomeAutomationDevices
    target = HomeAutomationDeviceMonitorTarget()
