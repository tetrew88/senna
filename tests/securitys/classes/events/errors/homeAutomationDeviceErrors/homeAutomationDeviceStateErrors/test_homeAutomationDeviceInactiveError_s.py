"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceStateErrors.homeAutomationDeviceInactiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceInactiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceInactiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceInactiveError
    target = HomeAutomationDeviceTarget()
