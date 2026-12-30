"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceAccessErrors.failedInspectHomeAutomationDevice import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInspectHomeAutomationDevice_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInspectHomeAutomationDevice

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInspectHomeAutomationDevice
    target = HomeAutomationDeviceTarget()
