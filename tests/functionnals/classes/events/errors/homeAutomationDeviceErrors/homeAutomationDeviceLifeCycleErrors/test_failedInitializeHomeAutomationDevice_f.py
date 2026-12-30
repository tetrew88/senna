"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceLifeCycleErrors.failedInitializeHomeAutomationDevice import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInitializeHomeAutomationDevice_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInitializeHomeAutomationDevice

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInitializeHomeAutomationDevice
    target = HomeAutomationDeviceTarget()
