"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.homeAutomationDeviceMonitorEvents.homeAutomationDeviceMonitorComparisonEvents.homeAutomationDeviceMonitorDiffChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceMonitorDiffChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceMonitorDiffChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceMonitorDiffChecked
    target = HomeAutomationDeviceMonitorTarget()
