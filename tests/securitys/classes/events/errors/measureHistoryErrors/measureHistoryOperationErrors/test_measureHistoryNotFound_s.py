"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryOperationErrors.measureHistoryNotFound import *
from tests.commons.commonTargetEventTests_s import *

class Test_measureHistoryNotFound_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MeasureHistoryNotFound

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MeasureHistoryNotFound
    target = MeasureHistoryTarget()
