"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceMetadataErrors.failedUpdateHomeAutomationDeviceIdentity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateHomeAutomationDeviceIdentity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateHomeAutomationDeviceIdentity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateHomeAutomationDeviceIdentity
    target = HomeAutomationDeviceTarget()
