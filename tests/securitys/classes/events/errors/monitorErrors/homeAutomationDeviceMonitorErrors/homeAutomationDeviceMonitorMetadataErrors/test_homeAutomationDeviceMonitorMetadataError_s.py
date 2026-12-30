"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.homeAutomationDeviceMonitorErrors.homeAutomationDeviceMonitorMetadataErrors.homeAutomationDeviceMonitorMetadataError import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceMonitorMetadataError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceMonitorMetadataError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceMonitorMetadataError
    target = HomeAutomationDeviceMonitorTarget()
