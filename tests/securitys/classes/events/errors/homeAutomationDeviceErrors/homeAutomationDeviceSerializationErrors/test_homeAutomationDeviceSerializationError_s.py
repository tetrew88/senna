"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceSerializationErrors.homeAutomationDeviceSerializationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceSerializationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceSerializationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceSerializationError
    target = HomeAutomationDeviceTarget()
