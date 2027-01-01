"""extra import"""
import unittest

"""core imports"""
from classes.events.measureHistoryEvents.measureHistoryStateEvents.measureHistoryUnlocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_measureHistoryUnlocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MeasureHistoryUnlocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MeasureHistoryUnlocked
    target = MeasureHistoryTarget()
