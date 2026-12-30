"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceAccessErrors.failedInspectHomeAutomationDevice import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInspectHomeAutomationDevice_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInspectHomeAutomationDevice

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInspectHomeAutomationDevice
    target = HomeAutomationDeviceTarget()
