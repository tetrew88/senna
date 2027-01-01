"""extra import"""
import unittest

"""core imports"""
from classes.events.measureHistoryEvents.measureHistoryStateEvents.measureHistoryPriorityChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_measureHistoryPriorityChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MeasureHistoryPriorityChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MeasureHistoryPriorityChanged
    target = MeasureHistoryTarget()
