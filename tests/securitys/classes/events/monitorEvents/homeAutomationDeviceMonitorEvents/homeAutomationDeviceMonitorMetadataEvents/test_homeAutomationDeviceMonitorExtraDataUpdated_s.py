"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.homeAutomationDeviceMonitorEvents.homeAutomationDeviceMonitorMetadataEvents.homeAutomationDeviceMonitorExtraDataUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceMonitorExtraDataUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceMonitorExtraDataUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceMonitorExtraDataUpdated
    target = HomeAutomationDeviceMonitorTarget()
