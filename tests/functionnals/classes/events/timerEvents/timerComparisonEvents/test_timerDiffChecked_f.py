"""extra import"""
import unittest

"""core imports"""
from classes.events.timerEvents.timerComparisonEvents.timerDiffChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_timerDiffChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the TimerDiffChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = TimerDiffChecked
    target = TimerTarget()
