"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistorySerializationErrors.measureHistorySerializationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_measureHistorySerializationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MeasureHistorySerializationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MeasureHistorySerializationError
    target = MeasureHistoryTarget()
