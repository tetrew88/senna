"""extra import"""
import unittest

"""core imports"""
from classes.events.measureHistoryEvents.measureHistorySerializationEvents.measureHistorySerializationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_measureHistorySerializationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MeasureHistorySerializationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MeasureHistorySerializationEvent
    target = MeasureHistoryTarget()
