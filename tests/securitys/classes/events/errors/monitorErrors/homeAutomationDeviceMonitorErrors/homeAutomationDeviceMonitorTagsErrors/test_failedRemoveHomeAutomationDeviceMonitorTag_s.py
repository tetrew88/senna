"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.homeAutomationDeviceMonitorErrors.homeAutomationDeviceMonitorTagsErrors.failedRemoveHomeAutomationDeviceMonitorTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRemoveHomeAutomationDeviceMonitorTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRemoveHomeAutomationDeviceMonitorTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRemoveHomeAutomationDeviceMonitorTag
    target = HomeAutomationDeviceMonitorTarget()
