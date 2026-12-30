"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceAccessErrors.homeAutomationDeviceAccessError import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceAccessError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceAccessError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceAccessError
    target = HomeAutomationDeviceTarget()
