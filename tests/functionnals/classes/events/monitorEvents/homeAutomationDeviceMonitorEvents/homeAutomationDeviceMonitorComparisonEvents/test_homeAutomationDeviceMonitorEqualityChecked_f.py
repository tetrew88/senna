"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.homeAutomationDeviceMonitorEvents.homeAutomationDeviceMonitorComparisonEvents.homeAutomationDeviceMonitorEqualityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceMonitorEqualityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceMonitorEqualityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceMonitorEqualityChecked
    target = HomeAutomationDeviceMonitorTarget()
