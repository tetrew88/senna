"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.homeAutomationDeviceMonitorEvents.homeAutomationDeviceMonitorStorageEvents.homeAutomationDeviceMonitorRegistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceMonitorRegistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceMonitorRegistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceMonitorRegistered
    target = HomeAutomationDeviceMonitorTarget()
