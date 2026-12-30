"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueTagsErrors.homeAutomationDeviceValueTagsError import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceValueTagsError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceValueTagsError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceValueTagsError
    target = HomeAutomationDeviceValueTarget()
