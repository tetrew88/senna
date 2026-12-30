"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueStateErrors.homeAutomationDeviceValueUnlockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceValueUnlockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceValueUnlockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceValueUnlockedError
    target = HomeAutomationDeviceValueTarget()
