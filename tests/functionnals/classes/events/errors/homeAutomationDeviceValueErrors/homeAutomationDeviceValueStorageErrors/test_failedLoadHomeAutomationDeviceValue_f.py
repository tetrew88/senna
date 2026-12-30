"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueStorageErrors.failedLoadHomeAutomationDeviceValue import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLoadHomeAutomationDeviceValue_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLoadHomeAutomationDeviceValue

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLoadHomeAutomationDeviceValue
    target = HomeAutomationDeviceValueTarget()
