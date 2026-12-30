"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceStateErrors.failedActivateHomeAutomationDevice import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedActivateHomeAutomationDevice_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedActivateHomeAutomationDevice

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedActivateHomeAutomationDevice
    target = HomeAutomationDeviceTarget()
