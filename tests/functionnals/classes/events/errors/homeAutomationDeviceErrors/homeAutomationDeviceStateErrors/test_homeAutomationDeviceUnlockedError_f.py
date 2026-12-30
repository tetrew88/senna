"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceStateErrors.homeAutomationDeviceUnlockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceUnlockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceUnlockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceUnlockedError
    target = HomeAutomationDeviceTarget()
