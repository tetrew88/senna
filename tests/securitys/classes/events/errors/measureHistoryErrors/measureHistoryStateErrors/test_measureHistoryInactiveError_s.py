"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryStateErrors.measureHistoryInactiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_measureHistoryInactiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MeasureHistoryInactiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MeasureHistoryInactiveError
    target = MeasureHistoryTarget()
