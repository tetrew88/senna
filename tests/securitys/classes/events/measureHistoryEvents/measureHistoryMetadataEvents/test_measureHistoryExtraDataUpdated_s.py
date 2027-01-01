"""extra import"""
import unittest

"""core imports"""
from classes.events.measureHistoryEvents.measureHistoryMetadataEvents.measureHistoryExtraDataUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_measureHistoryExtraDataUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MeasureHistoryExtraDataUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MeasureHistoryExtraDataUpdated
    target = MeasureHistoryTarget()
