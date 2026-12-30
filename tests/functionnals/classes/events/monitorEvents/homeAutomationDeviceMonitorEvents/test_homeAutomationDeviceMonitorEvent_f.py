"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.homeAutomationDeviceMonitorEvents.homeAutomationDeviceMonitorEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceMonitorEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceMonitorEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceMonitorEvent
    target = HomeAutomationDeviceMonitorTarget()
