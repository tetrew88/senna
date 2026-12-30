"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueOperationErrors.failedRequestHomeAutomationDeviceValue import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRequestHomeAutomationDeviceValue_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRequestHomeAutomationDeviceValue

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRequestHomeAutomationDeviceValue
    target = HomeAutomationDeviceValueTarget()
