"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.homeAutomationDeviceMonitorEvents.homeAutomationDeviceMonitorAccessEvents.homeAutomationDeviceMonitorInspected import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceMonitorInspected_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceMonitorInspected

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceMonitorInspected
    target = HomeAutomationDeviceMonitorTarget()
