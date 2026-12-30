"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceLifeCycleErrors.failedCreateHomeAutomationDevice import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCreateHomeAutomationDevice_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCreateHomeAutomationDevice

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCreateHomeAutomationDevice
    target = HomeAutomationDeviceTarget()
