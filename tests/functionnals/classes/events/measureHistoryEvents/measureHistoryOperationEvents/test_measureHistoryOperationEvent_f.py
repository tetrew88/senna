"""extra import"""
import unittest

"""core imports"""
from classes.events.measureHistoryEvents.measureHistoryOperationEvents.measureHistoryOperationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_measureHistoryOperationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MeasureHistoryOperationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MeasureHistoryOperationEvent
    target = MeasureHistoryTarget()
