"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.homeAutomationDeviceMonitorEvents.homeAutomationDeviceMonitorComparisonEvents.homeAutomationDeviceMonitorComparisonEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceMonitorComparisonEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceMonitorComparisonEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceMonitorComparisonEvent
    target = HomeAutomationDeviceMonitorTarget()
