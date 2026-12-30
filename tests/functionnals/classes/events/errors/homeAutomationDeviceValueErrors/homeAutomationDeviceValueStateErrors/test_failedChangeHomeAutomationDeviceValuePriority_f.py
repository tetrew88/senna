"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueStateErrors.failedChangeHomeAutomationDeviceValuePriority import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeHomeAutomationDeviceValuePriority_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeHomeAutomationDeviceValuePriority

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeHomeAutomationDeviceValuePriority
    target = HomeAutomationDeviceValueTarget()
