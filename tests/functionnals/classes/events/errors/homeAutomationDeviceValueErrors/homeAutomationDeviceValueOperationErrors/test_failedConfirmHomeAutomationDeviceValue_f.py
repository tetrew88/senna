"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueOperationErrors.failedConfirmHomeAutomationDeviceValue import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedConfirmHomeAutomationDeviceValue_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedConfirmHomeAutomationDeviceValue

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedConfirmHomeAutomationDeviceValue
    target = HomeAutomationDeviceValueTarget()
