"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryMetadataErrors.failedUpdateMeasureHistorySourceName import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateMeasureHistorySourceName_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateMeasureHistorySourceName

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateMeasureHistorySourceName
    target = MeasureHistoryTarget()
