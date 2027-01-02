"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerComparisonErrors.failedCheckTimerDiff import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckTimerDiff_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckTimerDiff

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckTimerDiff
    target = TimerTarget()
