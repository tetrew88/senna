"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.homeAutomationDeviceMonitorErrors.homeAutomationDeviceMonitorComparisonErrors.homeAutomationDeviceMonitorComparisonError import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceMonitorComparisonError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceMonitorComparisonError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceMonitorComparisonError
    target = HomeAutomationDeviceMonitorTarget()
