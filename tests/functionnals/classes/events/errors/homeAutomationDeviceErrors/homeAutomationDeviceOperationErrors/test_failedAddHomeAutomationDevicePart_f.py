"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceOperationErrors.failedAddHomeAutomationDevicePart import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedAddHomeAutomationDevicePart_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedAddHomeAutomationDevicePart

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedAddHomeAutomationDevicePart
    target = HomeAutomationDeviceTarget()
