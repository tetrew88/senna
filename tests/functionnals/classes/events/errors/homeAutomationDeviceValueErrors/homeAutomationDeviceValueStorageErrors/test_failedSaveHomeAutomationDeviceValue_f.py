"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueStorageErrors.failedSaveHomeAutomationDeviceValue import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSaveHomeAutomationDeviceValue_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSaveHomeAutomationDeviceValue

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSaveHomeAutomationDeviceValue
    target = HomeAutomationDeviceValueTarget()
