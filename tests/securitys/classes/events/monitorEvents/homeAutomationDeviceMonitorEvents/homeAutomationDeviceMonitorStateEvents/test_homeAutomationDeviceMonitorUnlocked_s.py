"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.homeAutomationDeviceMonitorEvents.homeAutomationDeviceMonitorStateEvents.homeAutomationDeviceMonitorUnlocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceMonitorUnlocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceMonitorUnlocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceMonitorUnlocked
    target = HomeAutomationDeviceMonitorTarget()
