"""extra import"""
import unittest

"""core imports"""
from classes.events.measureHistoryEvents.measureHistoryTagsEvents.measureHistoryTagsEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_measureHistoryTagsEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MeasureHistoryTagsEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MeasureHistoryTagsEvent
    target = MeasureHistoryTarget()
