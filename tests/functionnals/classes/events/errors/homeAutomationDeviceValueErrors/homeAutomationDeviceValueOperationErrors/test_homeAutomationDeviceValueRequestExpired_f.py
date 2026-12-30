"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueOperationErrors.homeAutomationDeviceValueRequestExpired import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceValueRequestExpired_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceValueRequestExpired

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceValueRequestExpired
    target = HomeAutomationDeviceValueTarget()
