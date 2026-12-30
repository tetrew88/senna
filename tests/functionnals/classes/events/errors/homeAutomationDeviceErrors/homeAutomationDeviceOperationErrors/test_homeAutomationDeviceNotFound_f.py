"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceOperationErrors.homeAutomationDeviceNotFound import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceNotFound_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceNotFound

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceNotFound
    target = HomeAutomationDeviceTarget()
