"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.homeAutomationDeviceMonitorEvents.homeAutomationDeviceMonitorSerializationEvents.homeAutomationDeviceMonitorSerializationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceMonitorSerializationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceMonitorSerializationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceMonitorSerializationEvent
    target = HomeAutomationDeviceMonitorTarget()
