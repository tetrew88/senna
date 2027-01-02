"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerLifeCycleErrors.failedUpdateTimerTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateTimerTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateTimerTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateTimerTimeToLive
    target = TimerTarget()
