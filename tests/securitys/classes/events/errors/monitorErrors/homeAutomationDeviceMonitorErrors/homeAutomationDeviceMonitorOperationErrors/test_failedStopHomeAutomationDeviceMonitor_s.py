"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.homeAutomationDeviceMonitorErrors.homeAutomationDeviceMonitorOperationErrors.failedStopHomeAutomationDeviceMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedStopHomeAutomationDeviceMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedStopHomeAutomationDeviceMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedStopHomeAutomationDeviceMonitor
    target = HomeAutomationDeviceMonitorTarget()
