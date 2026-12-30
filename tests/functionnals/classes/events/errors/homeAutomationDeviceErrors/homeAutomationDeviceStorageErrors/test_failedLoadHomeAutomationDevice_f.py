"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceStorageErrors.failedLoadHomeAutomationDevice import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLoadHomeAutomationDevice_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLoadHomeAutomationDevice

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLoadHomeAutomationDevice
    target = HomeAutomationDeviceTarget()
