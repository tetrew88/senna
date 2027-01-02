"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerStateErrors.failedDisableTimer import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDisableTimer_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDisableTimer

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDisableTimer
    target = TimerTarget()
