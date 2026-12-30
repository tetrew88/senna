"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.homeAutomationDeviceMonitorErrors.homeAutomationDeviceMonitorTagsErrors.failedAddHomeAutomationDeviceMonitorTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedAddHomeAutomationDeviceMonitorTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedAddHomeAutomationDeviceMonitorTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedAddHomeAutomationDeviceMonitorTag
    target = HomeAutomationDeviceMonitorTarget()
