"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.homeAutomationDeviceMonitorErrors.homeAutomationDeviceMonitorTagsErrors.failedRemoveHomeAutomationDeviceMonitorTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRemoveHomeAutomationDeviceMonitorTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRemoveHomeAutomationDeviceMonitorTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRemoveHomeAutomationDeviceMonitorTag
    target = HomeAutomationDeviceMonitorTarget()
