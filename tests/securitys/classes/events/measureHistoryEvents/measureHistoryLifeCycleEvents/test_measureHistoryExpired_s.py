"""extra import"""
import unittest

"""core imports"""
from classes.events.measureHistoryEvents.measureHistoryLifeCycleEvents.measureHistoryExpired import *
from tests.commons.commonTargetEventTests_s import *

class Test_measureHistoryExpired_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MeasureHistoryExpired

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MeasureHistoryExpired
    target = MeasureHistoryTarget()
