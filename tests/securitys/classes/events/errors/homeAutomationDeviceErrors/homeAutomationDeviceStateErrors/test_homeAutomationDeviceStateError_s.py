"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceStateErrors.homeAutomationDeviceStateError import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceStateError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceStateError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceStateError
    target = HomeAutomationDeviceTarget()
