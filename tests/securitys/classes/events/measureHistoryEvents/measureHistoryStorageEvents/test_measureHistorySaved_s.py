"""extra import"""
import unittest

"""core imports"""
from classes.events.measureHistoryEvents.measureHistoryStorageEvents.measureHistorySaved import *
from tests.commons.commonTargetEventTests_s import *

class Test_measureHistorySaved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MeasureHistorySaved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MeasureHistorySaved
    target = MeasureHistoryTarget()
