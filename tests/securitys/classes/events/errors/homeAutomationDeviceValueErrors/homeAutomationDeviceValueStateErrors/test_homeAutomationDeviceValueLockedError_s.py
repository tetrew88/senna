"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueStateErrors.homeAutomationDeviceValueLockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceValueLockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceValueLockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceValueLockedError
    target = HomeAutomationDeviceValueTarget()
