"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.homeAutomationDeviceMonitorErrors.homeAutomationDeviceMonitorStateErrors.failedCheckHomeAutomationDeviceMonitorConformity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckHomeAutomationDeviceMonitorConformity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckHomeAutomationDeviceMonitorConformity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckHomeAutomationDeviceMonitorConformity
    target = HomeAutomationDeviceMonitorTarget()
