"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryOperationErrors.measureHistoryOperationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_measureHistoryOperationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MeasureHistoryOperationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MeasureHistoryOperationError
    target = MeasureHistoryTarget()
