"""extra import"""
import unittest

"""core imports"""
from classes.events.measureHistoryEvents.measureHistoryLifeCycleEvents.measureHistoryCloned import *
from tests.commons.commonTargetEventTests_s import *

class Test_measureHistoryCloned_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MeasureHistoryCloned

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MeasureHistoryCloned
    target = MeasureHistoryTarget()
