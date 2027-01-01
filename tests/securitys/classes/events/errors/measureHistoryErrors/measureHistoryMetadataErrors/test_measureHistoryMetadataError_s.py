"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryMetadataErrors.measureHistoryMetadataError import *
from tests.commons.commonTargetEventTests_s import *

class Test_measureHistoryMetadataError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MeasureHistoryMetadataError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MeasureHistoryMetadataError
    target = MeasureHistoryTarget()
