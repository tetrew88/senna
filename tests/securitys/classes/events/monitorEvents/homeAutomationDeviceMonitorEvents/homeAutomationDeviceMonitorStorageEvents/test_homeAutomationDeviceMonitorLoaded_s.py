"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.homeAutomationDeviceMonitorEvents.homeAutomationDeviceMonitorStorageEvents.homeAutomationDeviceMonitorLoaded import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceMonitorLoaded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceMonitorLoaded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceMonitorLoaded
    target = HomeAutomationDeviceMonitorTarget()
