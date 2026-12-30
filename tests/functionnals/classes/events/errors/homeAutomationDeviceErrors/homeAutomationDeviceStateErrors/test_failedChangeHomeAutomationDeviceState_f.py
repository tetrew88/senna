"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceStateErrors.failedChangeHomeAutomationDeviceState import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeHomeAutomationDeviceState_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeHomeAutomationDeviceState

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeHomeAutomationDeviceState
    target = HomeAutomationDeviceTarget()
