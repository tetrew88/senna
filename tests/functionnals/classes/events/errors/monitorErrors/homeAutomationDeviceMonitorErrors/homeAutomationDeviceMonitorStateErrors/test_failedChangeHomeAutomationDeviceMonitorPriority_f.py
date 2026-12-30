"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.homeAutomationDeviceMonitorErrors.homeAutomationDeviceMonitorStateErrors.failedChangeHomeAutomationDeviceMonitorPriority import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeHomeAutomationDeviceMonitorPriority_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeHomeAutomationDeviceMonitorPriority

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeHomeAutomationDeviceMonitorPriority
    target = HomeAutomationDeviceMonitorTarget()
