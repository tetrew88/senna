"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryMetadataErrors.failedUpdateMeasureHistoryDescription import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateMeasureHistoryDescription_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateMeasureHistoryDescription

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateMeasureHistoryDescription
    target = MeasureHistoryTarget()
