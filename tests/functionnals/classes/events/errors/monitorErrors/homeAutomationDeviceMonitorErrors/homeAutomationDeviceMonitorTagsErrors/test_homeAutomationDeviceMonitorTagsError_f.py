"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.homeAutomationDeviceMonitorErrors.homeAutomationDeviceMonitorTagsErrors.homeAutomationDeviceMonitorTagsError import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceMonitorTagsError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceMonitorTagsError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceMonitorTagsError
    target = HomeAutomationDeviceMonitorTarget()
