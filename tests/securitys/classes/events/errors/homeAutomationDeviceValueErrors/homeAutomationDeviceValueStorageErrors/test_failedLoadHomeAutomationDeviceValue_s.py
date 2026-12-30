"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueStorageErrors.failedLoadHomeAutomationDeviceValue import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLoadHomeAutomationDeviceValue_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLoadHomeAutomationDeviceValue

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLoadHomeAutomationDeviceValue
    target = HomeAutomationDeviceValueTarget()
