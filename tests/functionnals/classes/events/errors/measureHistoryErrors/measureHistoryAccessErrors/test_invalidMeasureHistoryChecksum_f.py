"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryAccessErrors.invalidMeasureHistoryChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_invalidMeasureHistoryChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InvalidMeasureHistoryChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InvalidMeasureHistoryChecksum
    target = MeasureHistoryTarget()
