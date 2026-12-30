"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueAccessErrors.failedInspectHomeAutomationDeviceValue import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInspectHomeAutomationDeviceValue_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInspectHomeAutomationDeviceValue

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInspectHomeAutomationDeviceValue
    target = HomeAutomationDeviceValueTarget()
