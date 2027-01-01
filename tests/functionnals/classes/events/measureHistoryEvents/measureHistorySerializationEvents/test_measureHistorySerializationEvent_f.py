"""extra import"""
import unittest

"""core imports"""
from classes.events.measureHistoryEvents.measureHistorySerializationEvents.measureHistorySerializationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_measureHistorySerializationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MeasureHistorySerializationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MeasureHistorySerializationEvent
    target = MeasureHistoryTarget()
