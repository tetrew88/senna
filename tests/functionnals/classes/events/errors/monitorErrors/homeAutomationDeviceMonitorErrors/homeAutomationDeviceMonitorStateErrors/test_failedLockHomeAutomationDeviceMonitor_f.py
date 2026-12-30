"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.homeAutomationDeviceMonitorErrors.homeAutomationDeviceMonitorStateErrors.failedLockHomeAutomationDeviceMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLockHomeAutomationDeviceMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLockHomeAutomationDeviceMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLockHomeAutomationDeviceMonitor
    target = HomeAutomationDeviceMonitorTarget()
