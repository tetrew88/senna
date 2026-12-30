"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueStateErrors.homeAutomationDeviceValueActiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceValueActiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceValueActiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceValueActiveError
    target = HomeAutomationDeviceValueTarget()
