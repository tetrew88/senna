"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.homeAutomationDeviceMonitorEvents.homeAutomationDeviceMonitorOperationEvents.homeAutomationDeviceMonitorStarted import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceMonitorStarted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceMonitorStarted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceMonitorStarted
    target = HomeAutomationDeviceMonitorTarget()
