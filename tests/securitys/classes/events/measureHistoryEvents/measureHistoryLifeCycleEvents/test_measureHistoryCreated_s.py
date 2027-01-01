"""extra import"""
import unittest

"""core imports"""
from classes.events.measureHistoryEvents.measureHistoryLifeCycleEvents.measureHistoryCreated import *
from tests.commons.commonTargetEventTests_s import *

class Test_measureHistoryCreated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MeasureHistoryCreated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MeasureHistoryCreated
    target = MeasureHistoryTarget()
