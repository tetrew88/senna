"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.homeAutomationDeviceMonitorEvents.homeAutomationDeviceMonitorLifeCycleEvents.homeAutomationDeviceMonitorInitialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceMonitorInitialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceMonitorInitialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceMonitorInitialized
    target = HomeAutomationDeviceMonitorTarget()
