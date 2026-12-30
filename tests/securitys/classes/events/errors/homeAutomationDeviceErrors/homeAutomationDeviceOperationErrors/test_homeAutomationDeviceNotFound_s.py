"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceOperationErrors.homeAutomationDeviceNotFound import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceNotFound_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceNotFound

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceNotFound
    target = HomeAutomationDeviceTarget()
