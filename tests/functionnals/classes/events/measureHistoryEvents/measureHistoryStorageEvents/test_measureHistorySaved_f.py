"""extra import"""
import unittest

"""core imports"""
from classes.events.measureHistoryEvents.measureHistoryStorageEvents.measureHistorySaved import *
from tests.commons.commonTargetEventTests_f import *

class Test_measureHistorySaved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MeasureHistorySaved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MeasureHistorySaved
    target = MeasureHistoryTarget()
