"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.homeAutomationDeviceMonitorErrors.homeAutomationDeviceMonitorSerializationErrors.failedSerializeHomeAutomationDeviceMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSerializeHomeAutomationDeviceMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSerializeHomeAutomationDeviceMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSerializeHomeAutomationDeviceMonitor
    target = HomeAutomationDeviceMonitorTarget()
