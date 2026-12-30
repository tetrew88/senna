"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceLifeCycleErrors.failedCreateHomeAutomationDevice import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCreateHomeAutomationDevice_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCreateHomeAutomationDevice

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCreateHomeAutomationDevice
    target = HomeAutomationDeviceTarget()
