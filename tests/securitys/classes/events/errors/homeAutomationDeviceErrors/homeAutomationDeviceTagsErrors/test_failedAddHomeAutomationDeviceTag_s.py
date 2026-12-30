"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceTagsErrors.failedAddHomeAutomationDeviceTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedAddHomeAutomationDeviceTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedAddHomeAutomationDeviceTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedAddHomeAutomationDeviceTag
    target = HomeAutomationDeviceTarget()
