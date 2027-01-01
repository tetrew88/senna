"""extra import"""
import unittest

"""core imports"""
from classes.events.measureHistoryEvents.measureHistoryStateEvents.measureHistoryLocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_measureHistoryLocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MeasureHistoryLocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MeasureHistoryLocked
    target = MeasureHistoryTarget()
