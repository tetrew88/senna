"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.homeAutomationDeviceMonitorErrors.homeAutomationDeviceMonitorStateErrors.failedChangeHomeAutomationDeviceMonitorPriority import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeHomeAutomationDeviceMonitorPriority_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeHomeAutomationDeviceMonitorPriority

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeHomeAutomationDeviceMonitorPriority
    target = HomeAutomationDeviceMonitorTarget()
