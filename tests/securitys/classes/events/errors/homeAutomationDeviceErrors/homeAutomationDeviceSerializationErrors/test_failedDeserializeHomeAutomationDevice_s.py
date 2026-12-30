"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceSerializationErrors.failedDeserializeHomeAutomationDevice import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDeserializeHomeAutomationDevice_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDeserializeHomeAutomationDevice

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDeserializeHomeAutomationDevice
    target = HomeAutomationDeviceTarget()
