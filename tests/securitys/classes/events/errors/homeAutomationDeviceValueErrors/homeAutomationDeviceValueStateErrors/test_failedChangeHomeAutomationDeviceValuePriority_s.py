"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueStateErrors.failedChangeHomeAutomationDeviceValuePriority import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeHomeAutomationDeviceValuePriority_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeHomeAutomationDeviceValuePriority

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeHomeAutomationDeviceValuePriority
    target = HomeAutomationDeviceValueTarget()
