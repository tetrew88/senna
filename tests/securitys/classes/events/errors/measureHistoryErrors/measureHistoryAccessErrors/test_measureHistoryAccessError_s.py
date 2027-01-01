"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryAccessErrors.measureHistoryAccessError import *
from tests.commons.commonTargetEventTests_s import *

class Test_measureHistoryAccessError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MeasureHistoryAccessError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MeasureHistoryAccessError
    target = MeasureHistoryTarget()
