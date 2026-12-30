"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceOperationErrors.homeAutomationDeviceOperationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceOperationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceOperationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceOperationError
    target = HomeAutomationDeviceTarget()
