"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryTagsErrors.failedRemoveMeasureHistoryTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRemoveMeasureHistoryTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRemoveMeasureHistoryTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRemoveMeasureHistoryTag
    target = MeasureHistoryTarget()
