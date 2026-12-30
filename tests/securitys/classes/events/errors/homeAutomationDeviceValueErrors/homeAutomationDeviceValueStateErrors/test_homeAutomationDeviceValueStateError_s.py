"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueStateErrors.homeAutomationDeviceValueStateError import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceValueStateError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceValueStateError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceValueStateError
    target = HomeAutomationDeviceValueTarget()
