"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueTagsErrors.failedAddHomeAutomationDeviceValueTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedAddHomeAutomationDeviceValueTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedAddHomeAutomationDeviceValueTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedAddHomeAutomationDeviceValueTag
    target = HomeAutomationDeviceValueTarget()
