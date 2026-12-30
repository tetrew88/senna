"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceAccessErrors.homeAutomationDeviceAccessError import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceAccessError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceAccessError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceAccessError
    target = HomeAutomationDeviceTarget()
