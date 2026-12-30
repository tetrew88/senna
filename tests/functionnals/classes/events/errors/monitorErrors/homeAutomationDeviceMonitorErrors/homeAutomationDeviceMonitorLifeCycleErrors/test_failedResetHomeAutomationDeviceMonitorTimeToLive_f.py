"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.homeAutomationDeviceMonitorErrors.homeAutomationDeviceMonitorLifeCycleErrors.failedResetHomeAutomationDeviceMonitorTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedResetHomeAutomationDeviceMonitorTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedResetHomeAutomationDeviceMonitorTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedResetHomeAutomationDeviceMonitorTimeToLive
    target = HomeAutomationDeviceMonitorTarget()
