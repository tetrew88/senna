"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceStateErrors.failedLockHomeAutomationDevice import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLockHomeAutomationDevice_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLockHomeAutomationDevice

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLockHomeAutomationDevice
    target = HomeAutomationDeviceTarget()
