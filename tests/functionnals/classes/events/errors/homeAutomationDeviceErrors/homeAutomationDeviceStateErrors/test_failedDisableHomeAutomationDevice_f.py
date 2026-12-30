"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceStateErrors.failedDisableHomeAutomationDevice import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDisableHomeAutomationDevice_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDisableHomeAutomationDevice

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDisableHomeAutomationDevice
    target = HomeAutomationDeviceTarget()
