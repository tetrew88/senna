"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.homeAutomationDeviceMonitorEvents.homeAutomationDeviceMonitorStateEvents.homeAutomationDeviceMonitorStateEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceMonitorStateEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceMonitorStateEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceMonitorStateEvent
    target = HomeAutomationDeviceMonitorTarget()
