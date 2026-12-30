"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceStateErrors.homeAutomationDeviceReadOnlyError import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceReadOnlyError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceReadOnlyError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceReadOnlyError
    target = HomeAutomationDeviceTarget()
