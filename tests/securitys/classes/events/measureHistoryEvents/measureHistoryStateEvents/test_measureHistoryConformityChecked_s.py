"""extra import"""
import unittest

"""core imports"""
from classes.events.measureHistoryEvents.measureHistoryStateEvents.measureHistoryConformityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_measureHistoryConformityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MeasureHistoryConformityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MeasureHistoryConformityChecked
    target = MeasureHistoryTarget()
