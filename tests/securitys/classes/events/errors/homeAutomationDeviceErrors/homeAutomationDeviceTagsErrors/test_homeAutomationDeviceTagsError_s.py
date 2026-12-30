"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceTagsErrors.homeAutomationDeviceTagsError import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceTagsError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceTagsError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceTagsError
    target = HomeAutomationDeviceTarget()
