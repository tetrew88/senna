"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerLifeCycleErrors.failedResetTimerTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedResetTimerTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedResetTimerTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedResetTimerTimeToLive
    target = TimerTarget()
