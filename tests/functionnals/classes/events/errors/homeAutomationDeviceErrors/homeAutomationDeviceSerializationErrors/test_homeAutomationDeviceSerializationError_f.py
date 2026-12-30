"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceSerializationErrors.homeAutomationDeviceSerializationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceSerializationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceSerializationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceSerializationError
    target = HomeAutomationDeviceTarget()
