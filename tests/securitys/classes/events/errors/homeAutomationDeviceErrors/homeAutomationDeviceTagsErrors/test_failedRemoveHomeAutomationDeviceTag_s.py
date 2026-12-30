"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceTagsErrors.failedRemoveHomeAutomationDeviceTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRemoveHomeAutomationDeviceTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRemoveHomeAutomationDeviceTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRemoveHomeAutomationDeviceTag
    target = HomeAutomationDeviceTarget()
