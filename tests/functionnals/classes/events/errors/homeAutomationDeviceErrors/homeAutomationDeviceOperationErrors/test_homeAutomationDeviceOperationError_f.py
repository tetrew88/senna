"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceOperationErrors.homeAutomationDeviceOperationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceOperationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceOperationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceOperationError
    target = HomeAutomationDeviceTarget()
