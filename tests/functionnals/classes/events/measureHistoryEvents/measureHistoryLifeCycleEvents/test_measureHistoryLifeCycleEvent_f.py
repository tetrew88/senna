"""extra import"""
import unittest

"""core imports"""
from classes.events.measureHistoryEvents.measureHistoryLifeCycleEvents.measureHistoryLifeCycleEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_measureHistoryLifeCycleEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MeasureHistoryLifeCycleEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MeasureHistoryLifeCycleEvent
    target = MeasureHistoryTarget()
