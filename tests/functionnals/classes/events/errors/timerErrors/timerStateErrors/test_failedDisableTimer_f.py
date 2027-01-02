"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerStateErrors.failedDisableTimer import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDisableTimer_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDisableTimer

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDisableTimer
    target = TimerTarget()
