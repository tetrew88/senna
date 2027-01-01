"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryTagsErrors.failedUpdateMeasureHistoryTags import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateMeasureHistoryTags_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateMeasureHistoryTags

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateMeasureHistoryTags
    target = MeasureHistoryTarget()
