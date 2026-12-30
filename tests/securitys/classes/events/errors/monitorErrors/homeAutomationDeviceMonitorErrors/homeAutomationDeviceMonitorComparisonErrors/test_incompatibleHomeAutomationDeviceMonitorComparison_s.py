"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.homeAutomationDeviceMonitorErrors.homeAutomationDeviceMonitorComparisonErrors.incompatibleHomeAutomationDeviceMonitorComparison import *
from tests.commons.commonTargetEventTests_s import *

class Test_incompatibleHomeAutomationDeviceMonitorComparison_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the IncompatibleHomeAutomationDeviceMonitorComparison

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = IncompatibleHomeAutomationDeviceMonitorComparison
    target = HomeAutomationDeviceMonitorTarget()
