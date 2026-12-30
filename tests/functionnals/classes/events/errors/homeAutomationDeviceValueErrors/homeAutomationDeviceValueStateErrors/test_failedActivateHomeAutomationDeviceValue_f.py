"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueStateErrors.failedActivateHomeAutomationDeviceValue import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedActivateHomeAutomationDeviceValue_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedActivateHomeAutomationDeviceValue

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedActivateHomeAutomationDeviceValue
    target = HomeAutomationDeviceValueTarget()
