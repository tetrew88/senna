"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceAccessErrors.failedCheckHomeAutomationDeviceChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckHomeAutomationDeviceChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckHomeAutomationDeviceChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckHomeAutomationDeviceChecksum
    target = HomeAutomationDeviceTarget()
