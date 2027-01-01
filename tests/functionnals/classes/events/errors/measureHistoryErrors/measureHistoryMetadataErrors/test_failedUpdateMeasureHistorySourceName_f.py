"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryMetadataErrors.failedUpdateMeasureHistorySourceName import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateMeasureHistorySourceName_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateMeasureHistorySourceName

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateMeasureHistorySourceName
    target = MeasureHistoryTarget()
