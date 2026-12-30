"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceAccessEvents.homeAutomationDeviceChecksumVerified import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceChecksumVerified_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceChecksumVerified

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceChecksumVerified
    target = HomeAutomationDeviceTarget()
