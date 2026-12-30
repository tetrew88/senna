"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceAccessErrors.invalidHomeAutomationDeviceChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_invalidHomeAutomationDeviceChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InvalidHomeAutomationDeviceChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InvalidHomeAutomationDeviceChecksum
    target = HomeAutomationDeviceTarget()
