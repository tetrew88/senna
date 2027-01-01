"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryMetadataErrors.measureHistoryMetadataError import *
from tests.commons.commonTargetEventTests_f import *

class Test_measureHistoryMetadataError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MeasureHistoryMetadataError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MeasureHistoryMetadataError
    target = MeasureHistoryTarget()
