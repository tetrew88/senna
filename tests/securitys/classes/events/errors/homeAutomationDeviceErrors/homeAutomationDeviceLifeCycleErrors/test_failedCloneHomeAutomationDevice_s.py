"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceLifeCycleErrors.failedCloneHomeAutomationDevice import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCloneHomeAutomationDevice_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCloneHomeAutomationDevice

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCloneHomeAutomationDevice
    target = HomeAutomationDeviceTarget()
