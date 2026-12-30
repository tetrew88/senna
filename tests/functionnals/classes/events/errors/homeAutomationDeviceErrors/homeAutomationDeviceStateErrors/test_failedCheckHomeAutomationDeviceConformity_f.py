"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceStateErrors.failedCheckHomeAutomationDeviceConformity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckHomeAutomationDeviceConformity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckHomeAutomationDeviceConformity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckHomeAutomationDeviceConformity
    target = HomeAutomationDeviceTarget()
