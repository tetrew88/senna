"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueStorageErrors.failedUnregisterHomeAutomationDeviceValue import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnregisterHomeAutomationDeviceValue_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnregisterHomeAutomationDeviceValue

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnregisterHomeAutomationDeviceValue
    target = HomeAutomationDeviceValueTarget()
