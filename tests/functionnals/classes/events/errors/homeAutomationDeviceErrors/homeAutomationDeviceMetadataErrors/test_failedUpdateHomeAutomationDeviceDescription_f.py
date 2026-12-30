"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceMetadataErrors.failedUpdateHomeAutomationDeviceDescription import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateHomeAutomationDeviceDescription_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateHomeAutomationDeviceDescription

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateHomeAutomationDeviceDescription
    target = HomeAutomationDeviceTarget()
