"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceError import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceError
    target = HomeAutomationDeviceTarget()
