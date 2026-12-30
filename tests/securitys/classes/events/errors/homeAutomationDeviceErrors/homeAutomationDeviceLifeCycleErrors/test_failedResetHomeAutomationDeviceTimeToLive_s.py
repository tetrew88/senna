"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceLifeCycleErrors.failedResetHomeAutomationDeviceTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedResetHomeAutomationDeviceTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedResetHomeAutomationDeviceTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedResetHomeAutomationDeviceTimeToLive
    target = HomeAutomationDeviceTarget()
