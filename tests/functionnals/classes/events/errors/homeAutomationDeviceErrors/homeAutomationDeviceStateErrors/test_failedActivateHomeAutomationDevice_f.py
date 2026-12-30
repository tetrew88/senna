"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceStateErrors.failedActivateHomeAutomationDevice import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedActivateHomeAutomationDevice_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedActivateHomeAutomationDevice

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedActivateHomeAutomationDevice
    target = HomeAutomationDeviceTarget()
