"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceMetadataErrors.homeAutomationDeviceMetadataError import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceMetadataError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceMetadataError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceMetadataError
    target = HomeAutomationDeviceTarget()
