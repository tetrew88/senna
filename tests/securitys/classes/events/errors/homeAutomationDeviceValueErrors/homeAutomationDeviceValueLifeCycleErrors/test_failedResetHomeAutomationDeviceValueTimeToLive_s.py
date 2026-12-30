"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueLifeCycleErrors.failedResetHomeAutomationDeviceValueTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedResetHomeAutomationDeviceValueTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedResetHomeAutomationDeviceValueTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedResetHomeAutomationDeviceValueTimeToLive
    target = HomeAutomationDeviceValueTarget()
