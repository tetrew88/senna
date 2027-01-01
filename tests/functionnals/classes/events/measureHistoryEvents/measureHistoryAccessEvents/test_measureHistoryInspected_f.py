"""extra import"""
import unittest

"""core imports"""
from classes.events.measureHistoryEvents.measureHistoryAccessEvents.measureHistoryInspected import *
from tests.commons.commonTargetEventTests_f import *

class Test_measureHistoryInspected_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MeasureHistoryInspected

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MeasureHistoryInspected
    target = MeasureHistoryTarget()
