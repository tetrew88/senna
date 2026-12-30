"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceOperationErrors.failedAddHomeAutomationDevicePart import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedAddHomeAutomationDevicePart_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedAddHomeAutomationDevicePart

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedAddHomeAutomationDevicePart
    target = HomeAutomationDeviceTarget()
