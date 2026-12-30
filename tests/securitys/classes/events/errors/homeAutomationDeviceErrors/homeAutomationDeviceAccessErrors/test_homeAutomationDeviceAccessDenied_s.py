"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceAccessErrors.homeAutomationDeviceAccessDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceAccessDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceAccessDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceAccessDenied
    target = HomeAutomationDeviceTarget()
