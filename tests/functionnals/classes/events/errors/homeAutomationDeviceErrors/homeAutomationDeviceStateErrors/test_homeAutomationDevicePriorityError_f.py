"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceStateErrors.homeAutomationDevicePriorityError import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDevicePriorityError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDevicePriorityError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDevicePriorityError
    target = HomeAutomationDeviceTarget()
