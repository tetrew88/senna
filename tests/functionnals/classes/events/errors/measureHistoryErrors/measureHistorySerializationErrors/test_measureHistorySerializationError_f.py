"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistorySerializationErrors.measureHistorySerializationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_measureHistorySerializationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MeasureHistorySerializationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MeasureHistorySerializationError
    target = MeasureHistoryTarget()
