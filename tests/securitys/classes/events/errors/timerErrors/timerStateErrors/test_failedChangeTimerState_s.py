"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerStateErrors.failedChangeTimerState import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeTimerState_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeTimerState

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeTimerState
    target = TimerTarget()
