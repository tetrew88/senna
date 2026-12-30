"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.homeAutomationDeviceMonitorEvents.homeAutomationDeviceMonitorStorageEvents.homeAutomationDeviceMonitorSaved import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceMonitorSaved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceMonitorSaved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceMonitorSaved
    target = HomeAutomationDeviceMonitorTarget()
