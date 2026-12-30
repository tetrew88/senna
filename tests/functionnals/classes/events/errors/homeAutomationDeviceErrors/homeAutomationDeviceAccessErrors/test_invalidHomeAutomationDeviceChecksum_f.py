"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceAccessErrors.invalidHomeAutomationDeviceChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_invalidHomeAutomationDeviceChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InvalidHomeAutomationDeviceChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InvalidHomeAutomationDeviceChecksum
    target = HomeAutomationDeviceTarget()
