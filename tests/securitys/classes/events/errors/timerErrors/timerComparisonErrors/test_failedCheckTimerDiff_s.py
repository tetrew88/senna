"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerComparisonErrors.failedCheckTimerDiff import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckTimerDiff_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckTimerDiff

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckTimerDiff
    target = TimerTarget()
