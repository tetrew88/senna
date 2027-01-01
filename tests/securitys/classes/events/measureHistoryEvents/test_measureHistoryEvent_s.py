"""extra import"""
import unittest

"""core imports"""
from classes.events.measureHistoryEvents.measureHistoryEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_measureHistoryEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MeasureHistoryEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MeasureHistoryEvent
    target = MeasureHistoryTarget()
