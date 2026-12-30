"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueMetadataErrors.homeAutomationDeviceValueMetadataError import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceValueMetadataError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceValueMetadataError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceValueMetadataError
    target = HomeAutomationDeviceValueTarget()
