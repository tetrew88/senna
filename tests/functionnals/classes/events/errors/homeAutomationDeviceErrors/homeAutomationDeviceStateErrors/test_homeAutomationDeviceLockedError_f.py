"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceStateErrors.homeAutomationDeviceLockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceLockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceLockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceLockedError
    target = HomeAutomationDeviceTarget()
