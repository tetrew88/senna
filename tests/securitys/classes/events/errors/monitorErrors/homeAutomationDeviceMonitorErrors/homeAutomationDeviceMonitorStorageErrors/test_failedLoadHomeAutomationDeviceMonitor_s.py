"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.homeAutomationDeviceMonitorErrors.homeAutomationDeviceMonitorStorageErrors.failedLoadHomeAutomationDeviceMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLoadHomeAutomationDeviceMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLoadHomeAutomationDeviceMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLoadHomeAutomationDeviceMonitor
    target = HomeAutomationDeviceMonitorTarget()
