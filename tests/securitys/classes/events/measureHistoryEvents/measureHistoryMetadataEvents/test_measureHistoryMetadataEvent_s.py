"""extra import"""
import unittest

"""core imports"""
from classes.events.measureHistoryEvents.measureHistoryMetadataEvents.measureHistoryMetadataEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_measureHistoryMetadataEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MeasureHistoryMetadataEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MeasureHistoryMetadataEvent
    target = MeasureHistoryTarget()
