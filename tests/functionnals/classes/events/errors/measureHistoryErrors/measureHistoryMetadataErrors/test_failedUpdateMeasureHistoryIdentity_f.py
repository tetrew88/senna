"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryMetadataErrors.failedUpdateMeasureHistoryIdentity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateMeasureHistoryIdentity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateMeasureHistoryIdentity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateMeasureHistoryIdentity
    target = MeasureHistoryTarget()
