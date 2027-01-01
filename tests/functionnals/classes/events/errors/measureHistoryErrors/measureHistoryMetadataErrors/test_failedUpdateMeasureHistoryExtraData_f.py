"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryMetadataErrors.failedUpdateMeasureHistoryExtraData import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateMeasureHistoryExtraData_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateMeasureHistoryExtraData

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateMeasureHistoryExtraData
    target = MeasureHistoryTarget()
