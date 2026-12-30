"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceTagsErrors.failedAddHomeAutomationDeviceTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedAddHomeAutomationDeviceTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedAddHomeAutomationDeviceTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedAddHomeAutomationDeviceTag
    target = HomeAutomationDeviceTarget()
