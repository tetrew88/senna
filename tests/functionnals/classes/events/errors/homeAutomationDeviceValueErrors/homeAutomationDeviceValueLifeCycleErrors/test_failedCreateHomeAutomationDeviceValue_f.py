"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueLifeCycleErrors.failedCreateHomeAutomationDeviceValue import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCreateHomeAutomationDeviceValue_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCreateHomeAutomationDeviceValue

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCreateHomeAutomationDeviceValue
    target = HomeAutomationDeviceValueTarget()
