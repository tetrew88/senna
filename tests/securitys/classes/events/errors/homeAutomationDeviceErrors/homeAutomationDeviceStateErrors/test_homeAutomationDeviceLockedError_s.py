"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceStateErrors.homeAutomationDeviceLockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceLockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceLockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceLockedError
    target = HomeAutomationDeviceTarget()
