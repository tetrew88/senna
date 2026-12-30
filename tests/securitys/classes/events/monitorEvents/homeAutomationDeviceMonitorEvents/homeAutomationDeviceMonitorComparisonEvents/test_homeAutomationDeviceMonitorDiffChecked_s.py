"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.homeAutomationDeviceMonitorEvents.homeAutomationDeviceMonitorComparisonEvents.homeAutomationDeviceMonitorDiffChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceMonitorDiffChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceMonitorDiffChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceMonitorDiffChecked
    target = HomeAutomationDeviceMonitorTarget()
