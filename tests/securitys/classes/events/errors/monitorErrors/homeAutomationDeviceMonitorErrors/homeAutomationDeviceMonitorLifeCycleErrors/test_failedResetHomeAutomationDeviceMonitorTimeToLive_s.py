"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.homeAutomationDeviceMonitorErrors.homeAutomationDeviceMonitorLifeCycleErrors.failedResetHomeAutomationDeviceMonitorTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedResetHomeAutomationDeviceMonitorTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedResetHomeAutomationDeviceMonitorTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedResetHomeAutomationDeviceMonitorTimeToLive
    target = HomeAutomationDeviceMonitorTarget()
