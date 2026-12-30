"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueAccessErrors.failedCheckHomeAutomationDeviceValueChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckHomeAutomationDeviceValueChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckHomeAutomationDeviceValueChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckHomeAutomationDeviceValueChecksum
    target = HomeAutomationDeviceValueTarget()
