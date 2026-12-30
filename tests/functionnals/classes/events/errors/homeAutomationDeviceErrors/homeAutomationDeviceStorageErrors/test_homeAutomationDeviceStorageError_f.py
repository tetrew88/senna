"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceStorageErrors.homeAutomationDeviceStorageError import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceStorageError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceStorageError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceStorageError
    target = HomeAutomationDeviceTarget()
