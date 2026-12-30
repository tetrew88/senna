"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueStateErrors.failedChangeHomeAutomationDeviceValueState import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeHomeAutomationDeviceValueState_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeHomeAutomationDeviceValueState

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeHomeAutomationDeviceValueState
    target = HomeAutomationDeviceValueTarget()
