"""extra import"""
import unittest

"""core imports"""
from classes.events.measureHistoryEvents.measureHistoryTagsEvents.measureHistoryTagsEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_measureHistoryTagsEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MeasureHistoryTagsEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MeasureHistoryTagsEvent
    target = MeasureHistoryTarget()
