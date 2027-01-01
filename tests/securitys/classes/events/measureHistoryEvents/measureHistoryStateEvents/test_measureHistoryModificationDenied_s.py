"""extra import"""
import unittest

"""core imports"""
from classes.events.measureHistoryEvents.measureHistoryStateEvents.measureHistoryModificationDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_measureHistoryModificationDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MeasureHistoryModificationDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MeasureHistoryModificationDenied
    target = MeasureHistoryTarget()
