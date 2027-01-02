"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerComparisonErrors.timerComparisonError import *
from tests.commons.commonTargetEventTests_f import *

class Test_timerComparisonError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the TimerComparisonError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = TimerComparisonError
    target = TimerTarget()
