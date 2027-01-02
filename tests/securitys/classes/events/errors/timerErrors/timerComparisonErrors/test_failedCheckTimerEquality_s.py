"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerComparisonErrors.failedCheckTimerEquality import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckTimerEquality_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckTimerEquality

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckTimerEquality
    target = TimerTarget()
