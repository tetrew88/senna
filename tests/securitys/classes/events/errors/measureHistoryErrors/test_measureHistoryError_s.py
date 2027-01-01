"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryError import *
from tests.commons.commonTargetEventTests_s import *

class Test_measureHistoryError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MeasureHistoryError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MeasureHistoryError
    target = MeasureHistoryTarget()
