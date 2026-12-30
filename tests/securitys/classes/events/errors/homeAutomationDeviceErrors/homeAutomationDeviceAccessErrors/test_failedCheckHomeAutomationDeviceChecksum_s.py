"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceAccessErrors.failedCheckHomeAutomationDeviceChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckHomeAutomationDeviceChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckHomeAutomationDeviceChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckHomeAutomationDeviceChecksum
    target = HomeAutomationDeviceTarget()
