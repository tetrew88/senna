"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueAccessErrors.failedCheckHomeAutomationDeviceValueChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckHomeAutomationDeviceValueChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckHomeAutomationDeviceValueChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckHomeAutomationDeviceValueChecksum
    target = HomeAutomationDeviceValueTarget()
