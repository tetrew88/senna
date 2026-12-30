"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceStorageErrors.failedUnregisterHomeAutomationDevice import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnregisterHomeAutomationDevice_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnregisterHomeAutomationDevice

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnregisterHomeAutomationDevice
    target = HomeAutomationDeviceTarget()
