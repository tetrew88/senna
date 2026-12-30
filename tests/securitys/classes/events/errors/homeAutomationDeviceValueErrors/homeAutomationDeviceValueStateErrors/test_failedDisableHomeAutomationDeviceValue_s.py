"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueStateErrors.failedDisableHomeAutomationDeviceValue import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDisableHomeAutomationDeviceValue_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDisableHomeAutomationDeviceValue

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDisableHomeAutomationDeviceValue
    target = HomeAutomationDeviceValueTarget()
