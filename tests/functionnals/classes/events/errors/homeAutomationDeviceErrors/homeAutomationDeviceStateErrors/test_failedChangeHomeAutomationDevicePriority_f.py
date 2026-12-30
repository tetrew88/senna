"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceStateErrors.failedChangeHomeAutomationDevicePriority import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeHomeAutomationDevicePriority_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeHomeAutomationDevicePriority

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeHomeAutomationDevicePriority
    target = HomeAutomationDeviceTarget()
