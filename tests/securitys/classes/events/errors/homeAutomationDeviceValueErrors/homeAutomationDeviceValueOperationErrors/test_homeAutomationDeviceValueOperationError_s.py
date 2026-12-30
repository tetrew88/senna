"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueOperationErrors.homeAutomationDeviceValueOperationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceValueOperationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceValueOperationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceValueOperationError
    target = HomeAutomationDeviceValueTarget()
