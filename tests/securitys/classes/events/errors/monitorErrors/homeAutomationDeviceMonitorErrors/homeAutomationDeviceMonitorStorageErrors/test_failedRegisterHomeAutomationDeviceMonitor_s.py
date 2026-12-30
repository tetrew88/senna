"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.homeAutomationDeviceMonitorErrors.homeAutomationDeviceMonitorStorageErrors.failedRegisterHomeAutomationDeviceMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRegisterHomeAutomationDeviceMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRegisterHomeAutomationDeviceMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRegisterHomeAutomationDeviceMonitor
    target = HomeAutomationDeviceMonitorTarget()
