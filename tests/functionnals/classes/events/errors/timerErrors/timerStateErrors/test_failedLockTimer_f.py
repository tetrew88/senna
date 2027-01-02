"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerStateErrors.failedLockTimer import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLockTimer_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLockTimer

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLockTimer
    target = TimerTarget()
