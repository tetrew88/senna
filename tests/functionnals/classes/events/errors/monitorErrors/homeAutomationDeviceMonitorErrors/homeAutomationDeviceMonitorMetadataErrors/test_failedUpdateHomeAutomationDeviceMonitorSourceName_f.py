"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.homeAutomationDeviceMonitorErrors.homeAutomationDeviceMonitorMetadataErrors.failedUpdateHomeAutomationDeviceMonitorSourceName import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateHomeAutomationDeviceMonitorSourceName_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateHomeAutomationDeviceMonitorSourceName

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateHomeAutomationDeviceMonitorSourceName
    target = HomeAutomationDeviceMonitorTarget()
