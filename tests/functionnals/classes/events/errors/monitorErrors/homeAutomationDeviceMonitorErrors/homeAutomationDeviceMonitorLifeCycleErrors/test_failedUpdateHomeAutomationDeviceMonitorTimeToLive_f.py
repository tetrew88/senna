"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.homeAutomationDeviceMonitorErrors.homeAutomationDeviceMonitorLifeCycleErrors.failedUpdateHomeAutomationDeviceMonitorTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateHomeAutomationDeviceMonitorTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateHomeAutomationDeviceMonitorTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateHomeAutomationDeviceMonitorTimeToLive
    target = HomeAutomationDeviceMonitorTarget()
