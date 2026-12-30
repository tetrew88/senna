"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueSerializationErrors.failedDeserializeHomeAutomationDeviceValue import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDeserializeHomeAutomationDeviceValue_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDeserializeHomeAutomationDeviceValue

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDeserializeHomeAutomationDeviceValue
    target = HomeAutomationDeviceValueTarget()
