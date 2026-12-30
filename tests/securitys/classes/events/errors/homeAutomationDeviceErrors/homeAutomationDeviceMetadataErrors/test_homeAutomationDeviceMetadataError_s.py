"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceMetadataErrors.homeAutomationDeviceMetadataError import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceMetadataError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceMetadataError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceMetadataError
    target = HomeAutomationDeviceTarget()
