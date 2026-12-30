"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueMetadataErrors.homeAutomationDeviceValueMetadataError import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceValueMetadataError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceValueMetadataError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceValueMetadataError
    target = HomeAutomationDeviceValueTarget()
