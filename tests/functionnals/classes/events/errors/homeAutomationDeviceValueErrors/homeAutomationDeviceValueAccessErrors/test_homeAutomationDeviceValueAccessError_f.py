"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueAccessErrors.homeAutomationDeviceValueAccessError import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceValueAccessError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceValueAccessError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceValueAccessError
    target = HomeAutomationDeviceValueTarget()
