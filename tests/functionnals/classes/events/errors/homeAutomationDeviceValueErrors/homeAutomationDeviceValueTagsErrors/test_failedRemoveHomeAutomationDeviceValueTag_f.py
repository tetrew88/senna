"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueTagsErrors.failedRemoveHomeAutomationDeviceValueTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRemoveHomeAutomationDeviceValueTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRemoveHomeAutomationDeviceValueTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRemoveHomeAutomationDeviceValueTag
    target = HomeAutomationDeviceValueTarget()
