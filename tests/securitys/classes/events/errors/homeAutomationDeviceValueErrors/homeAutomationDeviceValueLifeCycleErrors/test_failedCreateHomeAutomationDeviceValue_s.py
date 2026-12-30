"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueLifeCycleErrors.failedCreateHomeAutomationDeviceValue import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCreateHomeAutomationDeviceValue_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCreateHomeAutomationDeviceValue

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCreateHomeAutomationDeviceValue
    target = HomeAutomationDeviceValueTarget()
