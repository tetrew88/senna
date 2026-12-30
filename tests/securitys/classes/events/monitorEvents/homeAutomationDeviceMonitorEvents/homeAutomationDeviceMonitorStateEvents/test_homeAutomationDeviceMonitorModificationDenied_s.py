"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.homeAutomationDeviceMonitorEvents.homeAutomationDeviceMonitorStateEvents.homeAutomationDeviceMonitorModificationDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceMonitorModificationDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceMonitorModificationDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceMonitorModificationDenied
    target = HomeAutomationDeviceMonitorTarget()
