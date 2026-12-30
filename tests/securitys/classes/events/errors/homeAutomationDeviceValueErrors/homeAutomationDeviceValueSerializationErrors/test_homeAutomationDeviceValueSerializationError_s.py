"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueSerializationErrors.homeAutomationDeviceValueSerializationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceValueSerializationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceValueSerializationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceValueSerializationError
    target = HomeAutomationDeviceValueTarget()
