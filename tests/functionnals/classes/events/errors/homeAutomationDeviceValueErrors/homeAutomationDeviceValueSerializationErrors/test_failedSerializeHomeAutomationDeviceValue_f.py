"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueSerializationErrors.failedSerializeHomeAutomationDeviceValue import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSerializeHomeAutomationDeviceValue_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSerializeHomeAutomationDeviceValue

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSerializeHomeAutomationDeviceValue
    target = HomeAutomationDeviceValueTarget()
