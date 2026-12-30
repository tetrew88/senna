"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueStorageErrors.failedSaveHomeAutomationDeviceValue import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSaveHomeAutomationDeviceValue_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSaveHomeAutomationDeviceValue

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSaveHomeAutomationDeviceValue
    target = HomeAutomationDeviceValueTarget()
