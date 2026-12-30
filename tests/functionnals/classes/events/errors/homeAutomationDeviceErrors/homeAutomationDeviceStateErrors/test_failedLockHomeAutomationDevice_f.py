"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceStateErrors.failedLockHomeAutomationDevice import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLockHomeAutomationDevice_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLockHomeAutomationDevice

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLockHomeAutomationDevice
    target = HomeAutomationDeviceTarget()
