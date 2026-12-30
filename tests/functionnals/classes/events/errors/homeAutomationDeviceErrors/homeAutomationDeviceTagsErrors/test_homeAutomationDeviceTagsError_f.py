"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceTagsErrors.homeAutomationDeviceTagsError import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceTagsError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceTagsError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceTagsError
    target = HomeAutomationDeviceTarget()
