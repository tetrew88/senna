"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.homeAutomationDeviceMonitorErrors.homeAutomationDeviceMonitorSerializationErrors.failedDeserializeHomeAutomationDeviceMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDeserializeHomeAutomationDeviceMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDeserializeHomeAutomationDeviceMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDeserializeHomeAutomationDeviceMonitor
    target = HomeAutomationDeviceMonitorTarget()
