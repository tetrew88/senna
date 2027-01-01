"""extra import"""
import unittest

"""core imports"""
from classes.events.measureHistoryEvents.measureHistoryTagsEvents.measureHistoryTagRemoved import *
from tests.commons.commonTargetEventTests_s import *

class Test_measureHistoryTagRemoved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MeasureHistoryTagRemoved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MeasureHistoryTagRemoved
    target = MeasureHistoryTarget()
