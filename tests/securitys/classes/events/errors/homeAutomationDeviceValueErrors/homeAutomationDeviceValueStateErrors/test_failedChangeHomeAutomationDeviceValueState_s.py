"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueStateErrors.failedChangeHomeAutomationDeviceValueState import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeHomeAutomationDeviceValueState_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeHomeAutomationDeviceValueState

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeHomeAutomationDeviceValueState
    target = HomeAutomationDeviceValueTarget()
