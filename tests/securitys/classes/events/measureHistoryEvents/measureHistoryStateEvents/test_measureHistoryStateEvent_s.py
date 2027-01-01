"""extra import"""
import unittest

"""core imports"""
from classes.events.measureHistoryEvents.measureHistoryStateEvents.measureHistoryStateEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_measureHistoryStateEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MeasureHistoryStateEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MeasureHistoryStateEvent
    target = MeasureHistoryTarget()
