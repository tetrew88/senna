"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceOperationErrors.homeAutomationDeviceNotReachable import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceNotReachable_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceNotReachable

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceNotReachable
    target = HomeAutomationDeviceTarget()
