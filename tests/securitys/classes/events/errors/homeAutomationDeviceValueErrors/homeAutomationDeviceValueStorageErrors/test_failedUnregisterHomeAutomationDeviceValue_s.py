"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueStorageErrors.failedUnregisterHomeAutomationDeviceValue import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnregisterHomeAutomationDeviceValue_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnregisterHomeAutomationDeviceValue

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnregisterHomeAutomationDeviceValue
    target = HomeAutomationDeviceValueTarget()
