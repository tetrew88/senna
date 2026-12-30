"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.homeAutomationDeviceMonitorEvents.homeAutomationDeviceMonitorStateEvents.homeAutomationDeviceMonitorActivated import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceMonitorActivated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceMonitorActivated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceMonitorActivated
    target = HomeAutomationDeviceMonitorTarget()
