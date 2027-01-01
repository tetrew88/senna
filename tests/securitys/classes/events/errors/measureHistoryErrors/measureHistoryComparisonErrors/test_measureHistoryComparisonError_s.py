"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryComparisonErrors.measureHistoryComparisonError import *
from tests.commons.commonTargetEventTests_s import *

class Test_measureHistoryComparisonError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MeasureHistoryComparisonError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MeasureHistoryComparisonError
    target = MeasureHistoryTarget()
