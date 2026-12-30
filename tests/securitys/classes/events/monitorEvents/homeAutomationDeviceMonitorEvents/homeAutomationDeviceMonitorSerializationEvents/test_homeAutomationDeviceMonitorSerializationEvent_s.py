"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.homeAutomationDeviceMonitorEvents.homeAutomationDeviceMonitorSerializationEvents.homeAutomationDeviceMonitorSerializationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceMonitorSerializationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceMonitorSerializationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceMonitorSerializationEvent
    target = HomeAutomationDeviceMonitorTarget()
