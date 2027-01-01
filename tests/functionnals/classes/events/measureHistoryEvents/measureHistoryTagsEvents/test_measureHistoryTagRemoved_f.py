"""extra import"""
import unittest

"""core imports"""
from classes.events.measureHistoryEvents.measureHistoryTagsEvents.measureHistoryTagRemoved import *
from tests.commons.commonTargetEventTests_f import *

class Test_measureHistoryTagRemoved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MeasureHistoryTagRemoved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MeasureHistoryTagRemoved
    target = MeasureHistoryTarget()
