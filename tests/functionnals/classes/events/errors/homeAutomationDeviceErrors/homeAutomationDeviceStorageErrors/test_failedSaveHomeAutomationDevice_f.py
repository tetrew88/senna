"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceStorageErrors.failedSaveHomeAutomationDevice import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSaveHomeAutomationDevice_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSaveHomeAutomationDevice

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSaveHomeAutomationDevice
    target = HomeAutomationDeviceTarget()
