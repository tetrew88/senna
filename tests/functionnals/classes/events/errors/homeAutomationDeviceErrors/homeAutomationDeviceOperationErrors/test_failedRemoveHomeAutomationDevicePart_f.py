"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceOperationErrors.failedRemoveHomeAutomationDevicePart import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRemoveHomeAutomationDevicePart_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRemoveHomeAutomationDevicePart

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRemoveHomeAutomationDevicePart
    target = HomeAutomationDeviceTarget()
