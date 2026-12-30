"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceStateErrors.homeAutomationDeviceUnlockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceUnlockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceUnlockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceUnlockedError
    target = HomeAutomationDeviceTarget()
