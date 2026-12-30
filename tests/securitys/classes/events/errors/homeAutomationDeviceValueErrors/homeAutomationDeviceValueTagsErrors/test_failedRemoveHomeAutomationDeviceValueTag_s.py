"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueTagsErrors.failedRemoveHomeAutomationDeviceValueTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRemoveHomeAutomationDeviceValueTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRemoveHomeAutomationDeviceValueTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRemoveHomeAutomationDeviceValueTag
    target = HomeAutomationDeviceValueTarget()
