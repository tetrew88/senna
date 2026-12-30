"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceStateErrors.failedUnlockHomeAutomationDevice import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnlockHomeAutomationDevice_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnlockHomeAutomationDevice

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnlockHomeAutomationDevice
    target = HomeAutomationDeviceTarget()
