"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryComparisonErrors.measureHistoryComparisonError import *
from tests.commons.commonTargetEventTests_f import *

class Test_measureHistoryComparisonError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MeasureHistoryComparisonError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MeasureHistoryComparisonError
    target = MeasureHistoryTarget()
