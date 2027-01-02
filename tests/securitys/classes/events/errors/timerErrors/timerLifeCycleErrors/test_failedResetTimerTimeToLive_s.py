"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerLifeCycleErrors.failedResetTimerTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedResetTimerTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedResetTimerTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedResetTimerTimeToLive
    target = TimerTarget()
