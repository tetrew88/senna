"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceStateErrors.failedDisableHomeAutomationDevice import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDisableHomeAutomationDevice_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDisableHomeAutomationDevice

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDisableHomeAutomationDevice
    target = HomeAutomationDeviceTarget()
