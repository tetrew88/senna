"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueStateErrors.homeAutomationDeviceValueReadOnlyError import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceValueReadOnlyError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceValueReadOnlyError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceValueReadOnlyError
    target = HomeAutomationDeviceValueTarget()
