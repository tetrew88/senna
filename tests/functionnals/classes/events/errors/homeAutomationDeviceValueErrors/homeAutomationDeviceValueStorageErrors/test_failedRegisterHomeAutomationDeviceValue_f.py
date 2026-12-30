"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueStorageErrors.failedRegisterHomeAutomationDeviceValue import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRegisterHomeAutomationDeviceValue_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRegisterHomeAutomationDeviceValue

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRegisterHomeAutomationDeviceValue
    target = HomeAutomationDeviceValueTarget()
