"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueStateErrors.failedCheckHomeAutomationDeviceValueConformity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckHomeAutomationDeviceValueConformity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckHomeAutomationDeviceValueConformity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckHomeAutomationDeviceValueConformity
    target = HomeAutomationDeviceValueTarget()
