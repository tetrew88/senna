"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.homeAutomationDeviceMonitorErrors.homeAutomationDeviceMonitorAccessErrors.homeAutomationDeviceMonitorAccessError import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceMonitorAccessError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceMonitorAccessError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceMonitorAccessError
    target = HomeAutomationDeviceMonitorTarget()
