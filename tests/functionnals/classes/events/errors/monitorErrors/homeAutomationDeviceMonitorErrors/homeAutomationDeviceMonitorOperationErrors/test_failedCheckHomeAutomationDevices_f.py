"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.homeAutomationDeviceMonitorErrors.homeAutomationDeviceMonitorOperationErrors.failedCheckHomeAutomationDevices import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckHomeAutomationDevices_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckHomeAutomationDevices

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckHomeAutomationDevices
    target = HomeAutomationDeviceMonitorTarget()
