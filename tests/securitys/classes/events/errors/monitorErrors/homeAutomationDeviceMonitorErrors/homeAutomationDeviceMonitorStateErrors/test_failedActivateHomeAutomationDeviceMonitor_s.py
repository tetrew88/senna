"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.homeAutomationDeviceMonitorErrors.homeAutomationDeviceMonitorStateErrors.failedActivateHomeAutomationDeviceMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedActivateHomeAutomationDeviceMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedActivateHomeAutomationDeviceMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedActivateHomeAutomationDeviceMonitor
    target = HomeAutomationDeviceMonitorTarget()
