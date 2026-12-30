"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueStateErrors.failedDisableHomeAutomationDeviceValue import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDisableHomeAutomationDeviceValue_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDisableHomeAutomationDeviceValue

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDisableHomeAutomationDeviceValue
    target = HomeAutomationDeviceValueTarget()
