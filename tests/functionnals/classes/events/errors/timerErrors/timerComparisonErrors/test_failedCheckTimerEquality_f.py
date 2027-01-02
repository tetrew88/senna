"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerComparisonErrors.failedCheckTimerEquality import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckTimerEquality_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckTimerEquality

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckTimerEquality
    target = TimerTarget()
