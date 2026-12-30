"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceSerializationErrors.failedSerializeHomeAutomationDevice import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSerializeHomeAutomationDevice_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSerializeHomeAutomationDevice

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSerializeHomeAutomationDevice
    target = HomeAutomationDeviceTarget()
