"""extra import"""
import unittest

"""core imports"""
from classes.events.measureHistoryEvents.measureHistoryAccessEvents.measureHistoryAccessEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_measureHistoryAccessEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MeasureHistoryAccessEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MeasureHistoryAccessEvent
    target = MeasureHistoryTarget()
