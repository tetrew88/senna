"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueOperationErrors.failedRequestHomeAutomationDeviceValue import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRequestHomeAutomationDeviceValue_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRequestHomeAutomationDeviceValue

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRequestHomeAutomationDeviceValue
    target = HomeAutomationDeviceValueTarget()
