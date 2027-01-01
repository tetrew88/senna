"""extra import"""
import unittest

"""core imports"""
from classes.events.measureHistoryEvents.measureHistoryTagsEvents.measureHistoryTagAdded import *
from tests.commons.commonTargetEventTests_f import *

class Test_measureHistoryTagAdded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MeasureHistoryTagAdded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MeasureHistoryTagAdded
    target = MeasureHistoryTarget()
