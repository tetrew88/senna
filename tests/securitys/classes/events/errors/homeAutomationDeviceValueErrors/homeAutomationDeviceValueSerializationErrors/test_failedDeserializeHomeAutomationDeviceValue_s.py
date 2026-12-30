"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueSerializationErrors.failedDeserializeHomeAutomationDeviceValue import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDeserializeHomeAutomationDeviceValue_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDeserializeHomeAutomationDeviceValue

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDeserializeHomeAutomationDeviceValue
    target = HomeAutomationDeviceValueTarget()
