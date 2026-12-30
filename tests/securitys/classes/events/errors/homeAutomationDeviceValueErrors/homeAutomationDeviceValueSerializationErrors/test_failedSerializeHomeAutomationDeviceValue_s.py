"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueSerializationErrors.failedSerializeHomeAutomationDeviceValue import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSerializeHomeAutomationDeviceValue_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSerializeHomeAutomationDeviceValue

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSerializeHomeAutomationDeviceValue
    target = HomeAutomationDeviceValueTarget()
