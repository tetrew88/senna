"""extra import"""
import unittest

"""core imports"""
from classes.events.measureHistoryEvents.measureHistoryLifeCycleEvents.measureHistoryInitialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_measureHistoryInitialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MeasureHistoryInitialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MeasureHistoryInitialized
    target = MeasureHistoryTarget()
