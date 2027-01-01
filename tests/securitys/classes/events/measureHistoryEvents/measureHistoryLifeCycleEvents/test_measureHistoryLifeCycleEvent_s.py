"""extra import"""
import unittest

"""core imports"""
from classes.events.measureHistoryEvents.measureHistoryLifeCycleEvents.measureHistoryLifeCycleEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_measureHistoryLifeCycleEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MeasureHistoryLifeCycleEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MeasureHistoryLifeCycleEvent
    target = MeasureHistoryTarget()
