"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.homeAutomationDeviceMonitorErrors.homeAutomationDeviceMonitorMetadataErrors.failedUpdateHomeAutomationDeviceMonitorDescription import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateHomeAutomationDeviceMonitorDescription_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateHomeAutomationDeviceMonitorDescription

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateHomeAutomationDeviceMonitorDescription
    target = HomeAutomationDeviceMonitorTarget()
