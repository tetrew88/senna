"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.homeAutomationDeviceMonitorEvents.homeAutomationDeviceMonitorSerializationEvents.homeAutomationDeviceMonitorSerialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceMonitorSerialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceMonitorSerialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceMonitorSerialized
    target = HomeAutomationDeviceMonitorTarget()
