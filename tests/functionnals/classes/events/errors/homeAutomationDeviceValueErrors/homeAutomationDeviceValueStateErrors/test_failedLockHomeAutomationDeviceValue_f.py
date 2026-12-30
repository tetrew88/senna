"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueStateErrors.failedLockHomeAutomationDeviceValue import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLockHomeAutomationDeviceValue_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLockHomeAutomationDeviceValue

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLockHomeAutomationDeviceValue
    target = HomeAutomationDeviceValueTarget()
