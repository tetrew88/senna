"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueLifeCycleErrors.failedCloneHomeAutomationDeviceValue import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCloneHomeAutomationDeviceValue_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCloneHomeAutomationDeviceValue

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCloneHomeAutomationDeviceValue
    target = HomeAutomationDeviceValueTarget()
