"""extra import"""
import unittest

"""core imports"""
from classes.events.measureHistoryEvents.measureHistoryTagsEvents.measureHistoryTagsUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_measureHistoryTagsUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MeasureHistoryTagsUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MeasureHistoryTagsUpdated
    target = MeasureHistoryTarget()
