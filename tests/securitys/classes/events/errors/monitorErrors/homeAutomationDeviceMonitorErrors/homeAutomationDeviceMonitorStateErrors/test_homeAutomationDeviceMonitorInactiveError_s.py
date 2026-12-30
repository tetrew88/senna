"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.homeAutomationDeviceMonitorErrors.homeAutomationDeviceMonitorStateErrors.homeAutomationDeviceMonitorInactiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceMonitorInactiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceMonitorInactiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceMonitorInactiveError
    target = HomeAutomationDeviceMonitorTarget()
