"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceSerializationErrors.failedSerializeHomeAutomationDevice import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSerializeHomeAutomationDevice_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSerializeHomeAutomationDevice

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSerializeHomeAutomationDevice
    target = HomeAutomationDeviceTarget()
