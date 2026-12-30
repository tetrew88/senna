"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceStateErrors.homeAutomationDeviceReadOnlyError import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceReadOnlyError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceReadOnlyError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceReadOnlyError
    target = HomeAutomationDeviceTarget()
