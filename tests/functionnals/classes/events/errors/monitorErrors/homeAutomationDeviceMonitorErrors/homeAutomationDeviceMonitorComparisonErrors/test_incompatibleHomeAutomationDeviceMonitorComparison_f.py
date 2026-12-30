"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.homeAutomationDeviceMonitorErrors.homeAutomationDeviceMonitorComparisonErrors.incompatibleHomeAutomationDeviceMonitorComparison import *
from tests.commons.commonTargetEventTests_f import *

class Test_incompatibleHomeAutomationDeviceMonitorComparison_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the IncompatibleHomeAutomationDeviceMonitorComparison

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = IncompatibleHomeAutomationDeviceMonitorComparison
    target = HomeAutomationDeviceMonitorTarget()
