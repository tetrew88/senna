"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueStateErrors.failedUnlockHomeAutomationDeviceValue import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnlockHomeAutomationDeviceValue_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnlockHomeAutomationDeviceValue

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnlockHomeAutomationDeviceValue
    target = HomeAutomationDeviceValueTarget()
