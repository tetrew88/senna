"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerLifeCycleErrors.failedUpdateTimerTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateTimerTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateTimerTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateTimerTimeToLive
    target = TimerTarget()
