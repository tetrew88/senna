"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueLifeCycleErrors.failedInitializeHomeAutomationDeviceValue import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInitializeHomeAutomationDeviceValue_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInitializeHomeAutomationDeviceValue

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInitializeHomeAutomationDeviceValue
    target = HomeAutomationDeviceValueTarget()
