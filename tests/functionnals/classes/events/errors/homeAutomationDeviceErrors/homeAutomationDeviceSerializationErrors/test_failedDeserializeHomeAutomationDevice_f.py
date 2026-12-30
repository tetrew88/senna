"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceSerializationErrors.failedDeserializeHomeAutomationDevice import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDeserializeHomeAutomationDevice_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDeserializeHomeAutomationDevice

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDeserializeHomeAutomationDevice
    target = HomeAutomationDeviceTarget()
