"""extra import"""
import unittest

"""core imports"""
from classes.events.measureHistoryEvents.measureHistoryTagsEvents.measureHistoryTagsUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_measureHistoryTagsUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MeasureHistoryTagsUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MeasureHistoryTagsUpdated
    target = MeasureHistoryTarget()
