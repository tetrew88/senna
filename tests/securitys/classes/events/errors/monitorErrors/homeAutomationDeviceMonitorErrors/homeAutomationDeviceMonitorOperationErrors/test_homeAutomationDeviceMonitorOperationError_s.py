"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.homeAutomationDeviceMonitorErrors.homeAutomationDeviceMonitorOperationErrors.homeAutomationDeviceMonitorOperationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceMonitorOperationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceMonitorOperationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceMonitorOperationError
    target = HomeAutomationDeviceMonitorTarget()
