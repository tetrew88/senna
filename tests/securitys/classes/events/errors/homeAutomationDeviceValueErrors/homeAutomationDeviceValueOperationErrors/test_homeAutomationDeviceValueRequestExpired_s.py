"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueOperationErrors.homeAutomationDeviceValueRequestExpired import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceValueRequestExpired_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceValueRequestExpired

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceValueRequestExpired
    target = HomeAutomationDeviceValueTarget()
