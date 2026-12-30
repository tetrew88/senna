"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueStorageErrors.homeAutomationDeviceValueStorageError import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceValueStorageError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceValueStorageError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceValueStorageError
    target = HomeAutomationDeviceValueTarget()
