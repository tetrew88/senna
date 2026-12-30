"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceMetadataErrors.failedUpdateHomeAutomationDeviceExtraData import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateHomeAutomationDeviceExtraData_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateHomeAutomationDeviceExtraData

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateHomeAutomationDeviceExtraData
    target = HomeAutomationDeviceTarget()
