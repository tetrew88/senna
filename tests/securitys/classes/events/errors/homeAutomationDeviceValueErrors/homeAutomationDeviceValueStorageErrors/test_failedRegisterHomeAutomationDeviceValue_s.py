"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueStorageErrors.failedRegisterHomeAutomationDeviceValue import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRegisterHomeAutomationDeviceValue_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRegisterHomeAutomationDeviceValue

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRegisterHomeAutomationDeviceValue
    target = HomeAutomationDeviceValueTarget()
