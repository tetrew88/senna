"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.homeAutomationDeviceMonitorErrors.homeAutomationDeviceMonitorStateErrors.failedCheckHomeAutomationDeviceMonitorConformity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckHomeAutomationDeviceMonitorConformity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckHomeAutomationDeviceMonitorConformity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckHomeAutomationDeviceMonitorConformity
    target = HomeAutomationDeviceMonitorTarget()
