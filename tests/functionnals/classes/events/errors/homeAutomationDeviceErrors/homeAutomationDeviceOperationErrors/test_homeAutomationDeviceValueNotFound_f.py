"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceOperationErrors.homeAutomationDeviceValueNotFound import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceValueNotFound_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceValueNotFound

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceValueNotFound
    target = HomeAutomationDeviceTarget()
