"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceOperationErrors.failedRemoveHomeAutomationDevicePart import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRemoveHomeAutomationDevicePart_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRemoveHomeAutomationDevicePart

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRemoveHomeAutomationDevicePart
    target = HomeAutomationDeviceTarget()
