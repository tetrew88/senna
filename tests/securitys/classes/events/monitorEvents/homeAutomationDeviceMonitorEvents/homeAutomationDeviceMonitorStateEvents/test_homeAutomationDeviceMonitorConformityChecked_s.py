"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.homeAutomationDeviceMonitorEvents.homeAutomationDeviceMonitorStateEvents.homeAutomationDeviceMonitorConformityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceMonitorConformityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceMonitorConformityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceMonitorConformityChecked
    target = HomeAutomationDeviceMonitorTarget()
