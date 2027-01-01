"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryMetadataErrors.failedUpdateMeasureHistoryDescription import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateMeasureHistoryDescription_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateMeasureHistoryDescription

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateMeasureHistoryDescription
    target = MeasureHistoryTarget()
