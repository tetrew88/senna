"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceOperationErrors.homeAutomationDeviceNotReachable import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceNotReachable_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceNotReachable

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceNotReachable
    target = HomeAutomationDeviceTarget()
