"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueAccessErrors.homeAutomationDeviceValueAccessDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceValueAccessDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceValueAccessDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceValueAccessDenied
    target = HomeAutomationDeviceValueTarget()
