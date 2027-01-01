"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryStateErrors.measureHistoryUnlockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_measureHistoryUnlockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MeasureHistoryUnlockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MeasureHistoryUnlockedError
    target = MeasureHistoryTarget()
