"""extra import"""
import unittest

"""core imports"""
from classes.events.measureHistoryEvents.measureHistoryLifeCycleEvents.measureHistoryCloned import *
from tests.commons.commonTargetEventTests_f import *

class Test_measureHistoryCloned_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MeasureHistoryCloned

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MeasureHistoryCloned
    target = MeasureHistoryTarget()
