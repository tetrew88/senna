"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueAccessErrors.invalidHomeAutomationDeviceValueChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_invalidHomeAutomationDeviceValueChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InvalidHomeAutomationDeviceValueChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InvalidHomeAutomationDeviceValueChecksum
    target = HomeAutomationDeviceValueTarget()
