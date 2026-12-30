"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceStateErrors.failedCheckHomeAutomationDeviceConformity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckHomeAutomationDeviceConformity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckHomeAutomationDeviceConformity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckHomeAutomationDeviceConformity
    target = HomeAutomationDeviceTarget()
