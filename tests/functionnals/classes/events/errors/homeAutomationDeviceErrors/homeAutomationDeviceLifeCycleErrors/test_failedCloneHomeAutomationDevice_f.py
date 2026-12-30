"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceLifeCycleErrors.failedCloneHomeAutomationDevice import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCloneHomeAutomationDevice_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCloneHomeAutomationDevice

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCloneHomeAutomationDevice
    target = HomeAutomationDeviceTarget()
