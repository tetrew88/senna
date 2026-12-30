"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.homeAutomationDeviceMonitorErrors.homeAutomationDeviceMonitorComparisonErrors.homeAutomationDeviceMonitorComparisonError import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceMonitorComparisonError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceMonitorComparisonError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceMonitorComparisonError
    target = HomeAutomationDeviceMonitorTarget()
