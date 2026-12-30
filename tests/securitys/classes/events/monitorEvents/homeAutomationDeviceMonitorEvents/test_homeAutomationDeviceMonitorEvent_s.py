"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.homeAutomationDeviceMonitorEvents.homeAutomationDeviceMonitorEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceMonitorEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceMonitorEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceMonitorEvent
    target = HomeAutomationDeviceMonitorTarget()
