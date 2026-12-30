"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceStateErrors.homeAutomationDeviceInactiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceInactiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceInactiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceInactiveError
    target = HomeAutomationDeviceTarget()
