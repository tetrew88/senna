"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.homeAutomationDeviceMonitorEvents.homeAutomationDeviceMonitorMetadataEvents.homeAutomationDeviceMonitorIdentityUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceMonitorIdentityUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceMonitorIdentityUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceMonitorIdentityUpdated
    target = HomeAutomationDeviceMonitorTarget()
