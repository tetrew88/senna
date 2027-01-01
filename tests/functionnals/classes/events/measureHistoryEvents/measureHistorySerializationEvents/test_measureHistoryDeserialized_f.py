"""extra import"""
import unittest

"""core imports"""
from classes.events.measureHistoryEvents.measureHistorySerializationEvents.measureHistoryDeserialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_measureHistoryDeserialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MeasureHistoryDeserialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MeasureHistoryDeserialized
    target = MeasureHistoryTarget()
