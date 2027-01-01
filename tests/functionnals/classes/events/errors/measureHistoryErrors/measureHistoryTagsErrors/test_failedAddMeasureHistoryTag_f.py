"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryTagsErrors.failedAddMeasureHistoryTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedAddMeasureHistoryTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedAddMeasureHistoryTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedAddMeasureHistoryTag
    target = MeasureHistoryTarget()
