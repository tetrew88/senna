"""extra import"""
import unittest

"""core imports"""
from classes.events.measureHistoryEvents.measureHistoryStateEvents.measureHistoryDisabled import *
from tests.commons.commonTargetEventTests_s import *

class Test_measureHistoryDisabled_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MeasureHistoryDisabled

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MeasureHistoryDisabled
    target = MeasureHistoryTarget()
