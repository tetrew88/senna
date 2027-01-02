"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerStateErrors.failedChangeTimerState import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeTimerState_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeTimerState

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeTimerState
    target = TimerTarget()
