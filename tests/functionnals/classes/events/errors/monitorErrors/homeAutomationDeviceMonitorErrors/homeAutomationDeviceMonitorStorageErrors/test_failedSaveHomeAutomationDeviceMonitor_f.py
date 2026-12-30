"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.homeAutomationDeviceMonitorErrors.homeAutomationDeviceMonitorStorageErrors.failedSaveHomeAutomationDeviceMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSaveHomeAutomationDeviceMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSaveHomeAutomationDeviceMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSaveHomeAutomationDeviceMonitor
    target = HomeAutomationDeviceMonitorTarget()
