"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueAccessErrors.failedInspectHomeAutomationDeviceValue import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInspectHomeAutomationDeviceValue_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInspectHomeAutomationDeviceValue

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInspectHomeAutomationDeviceValue
    target = HomeAutomationDeviceValueTarget()
