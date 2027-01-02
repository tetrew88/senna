"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerComparisonErrors.incompatibleTimerComparison import *
from tests.commons.commonTargetEventTests_f import *

class Test_incompatibleTimerComparison_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the IncompatibleTimerComparison

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = IncompatibleTimerComparison
    target = TimerTarget()
