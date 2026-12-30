"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueMetadataErrors.failedUpdateHomeAutomationDeviceValueSourceName import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateHomeAutomationDeviceValueSourceName_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateHomeAutomationDeviceValueSourceName

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateHomeAutomationDeviceValueSourceName
    target = HomeAutomationDeviceValueTarget()
