"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerOperationErrors.failedPauseTimer import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedPauseTimer_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedPauseTimer

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedPauseTimer
    target = TimerTarget()
