"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueStateErrors.failedUnlockHomeAutomationDeviceValue import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnlockHomeAutomationDeviceValue_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnlockHomeAutomationDeviceValue

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnlockHomeAutomationDeviceValue
    target = HomeAutomationDeviceValueTarget()
