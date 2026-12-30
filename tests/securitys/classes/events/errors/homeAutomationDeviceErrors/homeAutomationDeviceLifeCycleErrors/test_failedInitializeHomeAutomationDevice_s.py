"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceLifeCycleErrors.failedInitializeHomeAutomationDevice import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInitializeHomeAutomationDevice_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInitializeHomeAutomationDevice

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInitializeHomeAutomationDevice
    target = HomeAutomationDeviceTarget()
