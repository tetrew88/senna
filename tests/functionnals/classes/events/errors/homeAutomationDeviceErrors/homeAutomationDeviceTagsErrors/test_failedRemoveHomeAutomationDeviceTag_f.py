"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceTagsErrors.failedRemoveHomeAutomationDeviceTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRemoveHomeAutomationDeviceTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRemoveHomeAutomationDeviceTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRemoveHomeAutomationDeviceTag
    target = HomeAutomationDeviceTarget()
