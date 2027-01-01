"""extra import"""
import unittest

"""core imports"""
from classes.events.measureHistoryEvents.measureHistoryLifeCycleEvents.measureHistoryUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_measureHistoryUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MeasureHistoryUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MeasureHistoryUpdated
    target = MeasureHistoryTarget()
