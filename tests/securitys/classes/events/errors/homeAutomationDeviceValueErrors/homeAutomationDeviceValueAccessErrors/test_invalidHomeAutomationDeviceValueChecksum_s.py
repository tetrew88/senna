"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueAccessErrors.invalidHomeAutomationDeviceValueChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_invalidHomeAutomationDeviceValueChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InvalidHomeAutomationDeviceValueChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InvalidHomeAutomationDeviceValueChecksum
    target = HomeAutomationDeviceValueTarget()
