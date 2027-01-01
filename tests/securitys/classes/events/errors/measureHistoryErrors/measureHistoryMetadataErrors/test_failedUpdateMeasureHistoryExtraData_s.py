"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryMetadataErrors.failedUpdateMeasureHistoryExtraData import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateMeasureHistoryExtraData_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateMeasureHistoryExtraData

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateMeasureHistoryExtraData
    target = MeasureHistoryTarget()
