"""extra import"""
import unittest

"""core imports"""
from classes.events.measureHistoryEvents.measureHistoryStateEvents.measureHistoryStateChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_measureHistoryStateChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MeasureHistoryStateChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MeasureHistoryStateChanged
    target = MeasureHistoryTarget()
