"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueStateErrors.failedActivateHomeAutomationDeviceValue import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedActivateHomeAutomationDeviceValue_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedActivateHomeAutomationDeviceValue

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedActivateHomeAutomationDeviceValue
    target = HomeAutomationDeviceValueTarget()
