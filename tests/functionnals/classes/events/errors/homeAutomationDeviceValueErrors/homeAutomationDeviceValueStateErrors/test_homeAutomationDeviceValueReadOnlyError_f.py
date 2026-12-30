"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueStateErrors.homeAutomationDeviceValueReadOnlyError import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceValueReadOnlyError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceValueReadOnlyError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceValueReadOnlyError
    target = HomeAutomationDeviceValueTarget()
