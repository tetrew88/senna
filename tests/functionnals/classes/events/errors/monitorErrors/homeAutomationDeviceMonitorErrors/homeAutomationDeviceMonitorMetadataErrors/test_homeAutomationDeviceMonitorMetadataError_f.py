"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.homeAutomationDeviceMonitorErrors.homeAutomationDeviceMonitorMetadataErrors.homeAutomationDeviceMonitorMetadataError import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceMonitorMetadataError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceMonitorMetadataError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceMonitorMetadataError
    target = HomeAutomationDeviceMonitorTarget()
