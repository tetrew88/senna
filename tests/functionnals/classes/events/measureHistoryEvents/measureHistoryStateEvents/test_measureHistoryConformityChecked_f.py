"""extra import"""
import unittest

"""core imports"""
from classes.events.measureHistoryEvents.measureHistoryStateEvents.measureHistoryConformityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_measureHistoryConformityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MeasureHistoryConformityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MeasureHistoryConformityChecked
    target = MeasureHistoryTarget()
