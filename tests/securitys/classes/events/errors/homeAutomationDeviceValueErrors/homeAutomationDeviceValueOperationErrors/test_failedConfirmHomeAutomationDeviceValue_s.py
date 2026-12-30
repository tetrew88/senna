"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueOperationErrors.failedConfirmHomeAutomationDeviceValue import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedConfirmHomeAutomationDeviceValue_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedConfirmHomeAutomationDeviceValue

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedConfirmHomeAutomationDeviceValue
    target = HomeAutomationDeviceValueTarget()
