"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceMetadataErrors.failedUpdateHomeAutomationDeviceSourceName import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateHomeAutomationDeviceSourceName_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateHomeAutomationDeviceSourceName

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateHomeAutomationDeviceSourceName
    target = HomeAutomationDeviceTarget()
