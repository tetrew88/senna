"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceStateErrors.homeAutomationDeviceStateError import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceStateError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceStateError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceStateError
    target = HomeAutomationDeviceTarget()
