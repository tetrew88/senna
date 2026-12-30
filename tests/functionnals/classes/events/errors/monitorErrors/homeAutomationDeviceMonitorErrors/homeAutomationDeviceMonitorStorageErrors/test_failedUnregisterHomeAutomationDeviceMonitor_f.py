"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.homeAutomationDeviceMonitorErrors.homeAutomationDeviceMonitorStorageErrors.failedUnregisterHomeAutomationDeviceMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnregisterHomeAutomationDeviceMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnregisterHomeAutomationDeviceMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnregisterHomeAutomationDeviceMonitor
    target = HomeAutomationDeviceMonitorTarget()
