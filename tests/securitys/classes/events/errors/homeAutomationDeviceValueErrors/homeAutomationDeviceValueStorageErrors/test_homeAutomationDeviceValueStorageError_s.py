"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueStorageErrors.homeAutomationDeviceValueStorageError import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceValueStorageError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceValueStorageError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceValueStorageError
    target = HomeAutomationDeviceValueTarget()
