"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceOperationErrors.failedRemoveHomeAutomationDeviceValue import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRemoveHomeAutomationDeviceValue_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRemoveHomeAutomationDeviceValue

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRemoveHomeAutomationDeviceValue
    target = HomeAutomationDeviceTarget()
