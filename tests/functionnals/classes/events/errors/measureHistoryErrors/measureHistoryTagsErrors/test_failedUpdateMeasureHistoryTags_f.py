"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryTagsErrors.failedUpdateMeasureHistoryTags import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateMeasureHistoryTags_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateMeasureHistoryTags

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateMeasureHistoryTags
    target = MeasureHistoryTarget()
