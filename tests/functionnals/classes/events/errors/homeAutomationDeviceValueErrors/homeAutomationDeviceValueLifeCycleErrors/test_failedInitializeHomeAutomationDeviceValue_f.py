"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueLifeCycleErrors.failedInitializeHomeAutomationDeviceValue import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInitializeHomeAutomationDeviceValue_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInitializeHomeAutomationDeviceValue

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInitializeHomeAutomationDeviceValue
    target = HomeAutomationDeviceValueTarget()
