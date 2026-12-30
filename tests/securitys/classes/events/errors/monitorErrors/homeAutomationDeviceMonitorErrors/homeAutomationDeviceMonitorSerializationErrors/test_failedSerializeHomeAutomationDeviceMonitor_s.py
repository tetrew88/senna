"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.homeAutomationDeviceMonitorErrors.homeAutomationDeviceMonitorSerializationErrors.failedSerializeHomeAutomationDeviceMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSerializeHomeAutomationDeviceMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSerializeHomeAutomationDeviceMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSerializeHomeAutomationDeviceMonitor
    target = HomeAutomationDeviceMonitorTarget()
