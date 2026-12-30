"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueAccessEvents.homeAutomationDeviceValueChecksumVerified import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceValueChecksumVerified_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceValueChecksumVerified

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceValueChecksumVerified
    target = HomeAutomationDeviceValueTarget()
