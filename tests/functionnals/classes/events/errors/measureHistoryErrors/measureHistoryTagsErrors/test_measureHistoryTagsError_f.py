"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryTagsErrors.measureHistoryTagsError import *
from tests.commons.commonTargetEventTests_f import *

class Test_measureHistoryTagsError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MeasureHistoryTagsError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MeasureHistoryTagsError
    target = MeasureHistoryTarget()
