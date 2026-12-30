"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceOperationErrors.failedRemoveHomeAutomationDeviceValue import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRemoveHomeAutomationDeviceValue_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRemoveHomeAutomationDeviceValue

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRemoveHomeAutomationDeviceValue
    target = HomeAutomationDeviceTarget()
