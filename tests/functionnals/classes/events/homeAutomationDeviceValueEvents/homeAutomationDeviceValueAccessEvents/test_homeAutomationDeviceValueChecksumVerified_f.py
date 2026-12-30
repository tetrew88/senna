"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueAccessEvents.homeAutomationDeviceValueChecksumVerified import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceValueChecksumVerified_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceValueChecksumVerified

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceValueChecksumVerified
    target = HomeAutomationDeviceValueTarget()
