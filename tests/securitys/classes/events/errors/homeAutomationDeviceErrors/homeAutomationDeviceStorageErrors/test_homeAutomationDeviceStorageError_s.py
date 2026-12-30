"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceStorageErrors.homeAutomationDeviceStorageError import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceStorageError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceStorageError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceStorageError
    target = HomeAutomationDeviceTarget()
