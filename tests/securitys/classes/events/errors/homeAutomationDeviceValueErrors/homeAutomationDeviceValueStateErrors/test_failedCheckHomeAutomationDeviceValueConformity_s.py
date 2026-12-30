"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueStateErrors.failedCheckHomeAutomationDeviceValueConformity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckHomeAutomationDeviceValueConformity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckHomeAutomationDeviceValueConformity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckHomeAutomationDeviceValueConformity
    target = HomeAutomationDeviceValueTarget()
