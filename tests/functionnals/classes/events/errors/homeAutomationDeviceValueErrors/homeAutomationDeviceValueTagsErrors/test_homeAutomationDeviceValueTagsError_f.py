"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueTagsErrors.homeAutomationDeviceValueTagsError import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceValueTagsError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceValueTagsError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceValueTagsError
    target = HomeAutomationDeviceValueTarget()
