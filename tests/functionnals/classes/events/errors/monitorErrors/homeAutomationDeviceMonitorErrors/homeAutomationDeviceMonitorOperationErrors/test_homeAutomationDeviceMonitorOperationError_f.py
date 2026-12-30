"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.homeAutomationDeviceMonitorErrors.homeAutomationDeviceMonitorOperationErrors.homeAutomationDeviceMonitorOperationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceMonitorOperationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceMonitorOperationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceMonitorOperationError
    target = HomeAutomationDeviceMonitorTarget()
