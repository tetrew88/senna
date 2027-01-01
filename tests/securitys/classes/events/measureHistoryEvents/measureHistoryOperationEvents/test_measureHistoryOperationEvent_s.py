"""extra import"""
import unittest

"""core imports"""
from classes.events.measureHistoryEvents.measureHistoryOperationEvents.measureHistoryOperationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_measureHistoryOperationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MeasureHistoryOperationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MeasureHistoryOperationEvent
    target = MeasureHistoryTarget()
