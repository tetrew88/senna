"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueLifeCycleErrors.failedCloneHomeAutomationDeviceValue import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCloneHomeAutomationDeviceValue_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCloneHomeAutomationDeviceValue

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCloneHomeAutomationDeviceValue
    target = HomeAutomationDeviceValueTarget()
