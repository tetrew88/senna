"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.homeAutomationDeviceMonitorErrors.homeAutomationDeviceMonitorTagsErrors.homeAutomationDeviceMonitorTagsError import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceMonitorTagsError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceMonitorTagsError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceMonitorTagsError
    target = HomeAutomationDeviceMonitorTarget()
