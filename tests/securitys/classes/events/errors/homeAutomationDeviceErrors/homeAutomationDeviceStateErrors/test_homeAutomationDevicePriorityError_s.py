"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceStateErrors.homeAutomationDevicePriorityError import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDevicePriorityError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDevicePriorityError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDevicePriorityError
    target = HomeAutomationDeviceTarget()
