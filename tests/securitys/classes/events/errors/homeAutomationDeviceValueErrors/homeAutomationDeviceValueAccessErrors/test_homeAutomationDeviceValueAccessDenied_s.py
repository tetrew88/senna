"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueAccessErrors.homeAutomationDeviceValueAccessDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceValueAccessDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceValueAccessDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceValueAccessDenied
    target = HomeAutomationDeviceValueTarget()
