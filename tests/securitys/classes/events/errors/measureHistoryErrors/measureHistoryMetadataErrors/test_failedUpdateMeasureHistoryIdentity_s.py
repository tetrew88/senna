"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryMetadataErrors.failedUpdateMeasureHistoryIdentity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateMeasureHistoryIdentity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateMeasureHistoryIdentity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateMeasureHistoryIdentity
    target = MeasureHistoryTarget()
