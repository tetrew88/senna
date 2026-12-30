"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceAccessEvents.homeAutomationDeviceChecksumVerified import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceChecksumVerified_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceChecksumVerified

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceChecksumVerified
    target = HomeAutomationDeviceTarget()
