"""extra import"""
import unittest

"""core imports"""
from classes.events.measureHistoryEvents.measureHistorySerializationEvents.measureHistorySerialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_measureHistorySerialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MeasureHistorySerialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MeasureHistorySerialized
    target = MeasureHistoryTarget()
