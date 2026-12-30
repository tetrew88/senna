"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.homeAutomationDeviceMonitorErrors.homeAutomationDeviceMonitorAccessErrors.homeAutomationDeviceMonitorAccessDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceMonitorAccessDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceMonitorAccessDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceMonitorAccessDenied
    target = HomeAutomationDeviceMonitorTarget()
