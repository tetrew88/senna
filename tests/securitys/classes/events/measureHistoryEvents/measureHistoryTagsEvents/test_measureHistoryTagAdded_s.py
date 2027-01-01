"""extra import"""
import unittest

"""core imports"""
from classes.events.measureHistoryEvents.measureHistoryTagsEvents.measureHistoryTagAdded import *
from tests.commons.commonTargetEventTests_s import *

class Test_measureHistoryTagAdded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MeasureHistoryTagAdded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MeasureHistoryTagAdded
    target = MeasureHistoryTarget()
