"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceStateErrors.failedChangeHomeAutomationDeviceState import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeHomeAutomationDeviceState_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeHomeAutomationDeviceState

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeHomeAutomationDeviceState
    target = HomeAutomationDeviceTarget()
