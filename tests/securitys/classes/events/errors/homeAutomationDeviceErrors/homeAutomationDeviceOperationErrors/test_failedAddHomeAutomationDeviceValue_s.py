"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceOperationErrors.failedAddHomeAutomationDeviceValue import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedAddHomeAutomationDeviceValue_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedAddHomeAutomationDeviceValue

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedAddHomeAutomationDeviceValue
    target = HomeAutomationDeviceTarget()
