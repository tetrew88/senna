"""extra import"""
import unittest

"""core imports"""
from classes.events.measureHistoryEvents.measureHistoryEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_measureHistoryEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MeasureHistoryEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MeasureHistoryEvent
    target = MeasureHistoryTarget()
