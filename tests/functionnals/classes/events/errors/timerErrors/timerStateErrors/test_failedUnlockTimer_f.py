"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerStateErrors.failedUnlockTimer import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnlockTimer_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnlockTimer

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnlockTimer
    target = TimerTarget()
