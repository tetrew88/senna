"""extra import"""
import unittest

"""core imports"""
from classes.events.measureHistoryEvents.measureHistoryStateEvents.measureHistoryActivated import *
from tests.commons.commonTargetEventTests_s import *

class Test_measureHistoryActivated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MeasureHistoryActivated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MeasureHistoryActivated
    target = MeasureHistoryTarget()
