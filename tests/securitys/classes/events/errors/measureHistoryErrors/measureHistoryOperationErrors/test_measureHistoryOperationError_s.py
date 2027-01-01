"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryOperationErrors.measureHistoryOperationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_measureHistoryOperationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MeasureHistoryOperationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MeasureHistoryOperationError
    target = MeasureHistoryTarget()
