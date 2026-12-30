"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceStorageErrors.failedLoadHomeAutomationDevice import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLoadHomeAutomationDevice_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLoadHomeAutomationDevice

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLoadHomeAutomationDevice
    target = HomeAutomationDeviceTarget()
