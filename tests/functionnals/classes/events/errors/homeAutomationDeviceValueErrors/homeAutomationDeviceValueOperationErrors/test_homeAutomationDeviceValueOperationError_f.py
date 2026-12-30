"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueOperationErrors.homeAutomationDeviceValueOperationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceValueOperationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceValueOperationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceValueOperationError
    target = HomeAutomationDeviceValueTarget()
