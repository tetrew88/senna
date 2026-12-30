"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.homeAutomationDeviceMonitorErrors.homeAutomationDeviceMonitorTagsErrors.failedAddHomeAutomationDeviceMonitorTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedAddHomeAutomationDeviceMonitorTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedAddHomeAutomationDeviceMonitorTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedAddHomeAutomationDeviceMonitorTag
    target = HomeAutomationDeviceMonitorTarget()
