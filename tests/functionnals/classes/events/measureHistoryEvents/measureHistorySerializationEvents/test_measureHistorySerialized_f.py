"""extra import"""
import unittest

"""core imports"""
from classes.events.measureHistoryEvents.measureHistorySerializationEvents.measureHistorySerialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_measureHistorySerialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MeasureHistorySerialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MeasureHistorySerialized
    target = MeasureHistoryTarget()
