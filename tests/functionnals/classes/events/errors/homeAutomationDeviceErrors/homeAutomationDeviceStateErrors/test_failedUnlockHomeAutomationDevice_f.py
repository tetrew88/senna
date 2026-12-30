"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceStateErrors.failedUnlockHomeAutomationDevice import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnlockHomeAutomationDevice_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnlockHomeAutomationDevice

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnlockHomeAutomationDevice
    target = HomeAutomationDeviceTarget()
