"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceTagsErrors.failedUpdateHomeAutomationDeviceTags import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateHomeAutomationDeviceTags_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateHomeAutomationDeviceTags

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateHomeAutomationDeviceTags
    target = HomeAutomationDeviceTarget()
