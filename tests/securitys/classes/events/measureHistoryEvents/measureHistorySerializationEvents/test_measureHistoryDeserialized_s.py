"""extra import"""
import unittest

"""core imports"""
from classes.events.measureHistoryEvents.measureHistorySerializationEvents.measureHistoryDeserialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_measureHistoryDeserialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MeasureHistoryDeserialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MeasureHistoryDeserialized
    target = MeasureHistoryTarget()
