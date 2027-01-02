"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerComparisonErrors.incompatibleTimerComparison import *
from tests.commons.commonTargetEventTests_s import *

class Test_incompatibleTimerComparison_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the IncompatibleTimerComparison

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = IncompatibleTimerComparison
    target = TimerTarget()
