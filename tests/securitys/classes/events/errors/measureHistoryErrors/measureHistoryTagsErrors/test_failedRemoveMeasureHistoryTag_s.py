"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryTagsErrors.failedRemoveMeasureHistoryTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRemoveMeasureHistoryTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRemoveMeasureHistoryTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRemoveMeasureHistoryTag
    target = MeasureHistoryTarget()
