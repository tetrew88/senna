"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerStateErrors.failedLockTimer import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLockTimer_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLockTimer

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLockTimer
    target = TimerTarget()
