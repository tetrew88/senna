"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.homeAutomationDeviceMonitorEvents.homeAutomationDeviceMonitorLifeCycleEvents.homeAutomationDeviceMonitorExpired import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceMonitorExpired_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceMonitorExpired

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceMonitorExpired
    target = HomeAutomationDeviceMonitorTarget()
