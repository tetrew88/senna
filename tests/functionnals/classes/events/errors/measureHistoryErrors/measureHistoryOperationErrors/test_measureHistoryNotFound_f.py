"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryOperationErrors.measureHistoryNotFound import *
from tests.commons.commonTargetEventTests_f import *

class Test_measureHistoryNotFound_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MeasureHistoryNotFound

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MeasureHistoryNotFound
    target = MeasureHistoryTarget()
