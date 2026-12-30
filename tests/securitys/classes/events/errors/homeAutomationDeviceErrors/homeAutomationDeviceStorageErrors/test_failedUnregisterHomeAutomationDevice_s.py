"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceStorageErrors.failedUnregisterHomeAutomationDevice import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnregisterHomeAutomationDevice_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnregisterHomeAutomationDevice

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnregisterHomeAutomationDevice
    target = HomeAutomationDeviceTarget()
