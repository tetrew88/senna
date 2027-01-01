"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryTagsErrors.measureHistoryTagsError import *
from tests.commons.commonTargetEventTests_s import *

class Test_measureHistoryTagsError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MeasureHistoryTagsError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MeasureHistoryTagsError
    target = MeasureHistoryTarget()
