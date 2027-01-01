"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryError import *
from tests.commons.commonTargetEventTests_f import *

class Test_measureHistoryError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MeasureHistoryError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MeasureHistoryError
    target = MeasureHistoryTarget()
