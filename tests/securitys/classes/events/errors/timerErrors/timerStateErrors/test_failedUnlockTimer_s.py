"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerStateErrors.failedUnlockTimer import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnlockTimer_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnlockTimer

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnlockTimer
    target = TimerTarget()
