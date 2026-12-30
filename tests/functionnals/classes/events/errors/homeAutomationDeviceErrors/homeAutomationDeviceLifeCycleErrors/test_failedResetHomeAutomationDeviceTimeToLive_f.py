"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceLifeCycleErrors.failedResetHomeAutomationDeviceTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedResetHomeAutomationDeviceTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedResetHomeAutomationDeviceTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedResetHomeAutomationDeviceTimeToLive
    target = HomeAutomationDeviceTarget()
