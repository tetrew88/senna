"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueSerializationErrors.homeAutomationDeviceValueSerializationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceValueSerializationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceValueSerializationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceValueSerializationError
    target = HomeAutomationDeviceValueTarget()
