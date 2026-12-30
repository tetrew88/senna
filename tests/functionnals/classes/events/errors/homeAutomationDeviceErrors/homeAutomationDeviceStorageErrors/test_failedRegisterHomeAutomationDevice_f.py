"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceStorageErrors.failedRegisterHomeAutomationDevice import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRegisterHomeAutomationDevice_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRegisterHomeAutomationDevice

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRegisterHomeAutomationDevice
    target = HomeAutomationDeviceTarget()
