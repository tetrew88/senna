"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerComparisonErrors.timerComparisonError import *
from tests.commons.commonTargetEventTests_s import *

class Test_timerComparisonError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the TimerComparisonError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = TimerComparisonError
    target = TimerTarget()
