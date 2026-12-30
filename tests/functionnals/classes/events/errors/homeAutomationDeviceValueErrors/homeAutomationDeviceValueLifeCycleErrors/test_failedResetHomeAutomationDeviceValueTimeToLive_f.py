"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueLifeCycleErrors.failedResetHomeAutomationDeviceValueTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedResetHomeAutomationDeviceValueTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedResetHomeAutomationDeviceValueTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedResetHomeAutomationDeviceValueTimeToLive
    target = HomeAutomationDeviceValueTarget()
