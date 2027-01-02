"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerOperationErrors.failedPauseTimer import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedPauseTimer_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedPauseTimer

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedPauseTimer
    target = TimerTarget()
