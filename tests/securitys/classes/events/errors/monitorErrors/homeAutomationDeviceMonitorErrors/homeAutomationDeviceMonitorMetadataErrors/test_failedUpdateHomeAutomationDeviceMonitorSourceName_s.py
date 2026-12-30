"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.homeAutomationDeviceMonitorErrors.homeAutomationDeviceMonitorMetadataErrors.failedUpdateHomeAutomationDeviceMonitorSourceName import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateHomeAutomationDeviceMonitorSourceName_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateHomeAutomationDeviceMonitorSourceName

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateHomeAutomationDeviceMonitorSourceName
    target = HomeAutomationDeviceMonitorTarget()
