"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceOperationErrors.homeAutomationDeviceValueNotFound import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceValueNotFound_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceValueNotFound

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceValueNotFound
    target = HomeAutomationDeviceTarget()
