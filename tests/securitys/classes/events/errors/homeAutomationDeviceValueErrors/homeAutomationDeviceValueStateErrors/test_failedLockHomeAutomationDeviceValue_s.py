"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueStateErrors.failedLockHomeAutomationDeviceValue import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLockHomeAutomationDeviceValue_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLockHomeAutomationDeviceValue

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLockHomeAutomationDeviceValue
    target = HomeAutomationDeviceValueTarget()
