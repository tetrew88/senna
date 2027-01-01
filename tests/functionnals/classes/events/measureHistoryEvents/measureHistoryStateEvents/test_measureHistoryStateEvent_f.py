"""extra import"""
import unittest

"""core imports"""
from classes.events.measureHistoryEvents.measureHistoryStateEvents.measureHistoryStateEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_measureHistoryStateEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MeasureHistoryStateEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MeasureHistoryStateEvent
    target = MeasureHistoryTarget()
