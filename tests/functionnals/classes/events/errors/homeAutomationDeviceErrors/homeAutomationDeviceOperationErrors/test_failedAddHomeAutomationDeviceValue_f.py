"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceOperationErrors.failedAddHomeAutomationDeviceValue import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedAddHomeAutomationDeviceValue_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedAddHomeAutomationDeviceValue

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedAddHomeAutomationDeviceValue
    target = HomeAutomationDeviceTarget()
