"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.homeAutomationDeviceMonitorEvents.homeAutomationDeviceMonitorStateEvents.homeAutomationDeviceMonitorDisabled import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceMonitorDisabled_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceMonitorDisabled

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceMonitorDisabled
    target = HomeAutomationDeviceMonitorTarget()
