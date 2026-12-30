"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueStateErrors.homeAutomationDeviceValueInactiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceValueInactiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceValueInactiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceValueInactiveError
    target = HomeAutomationDeviceValueTarget()
