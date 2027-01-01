"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryAccessErrors.invalidMeasureHistoryChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_invalidMeasureHistoryChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InvalidMeasureHistoryChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InvalidMeasureHistoryChecksum
    target = MeasureHistoryTarget()
