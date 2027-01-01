"""extra import"""
import unittest

"""core imports"""
from classes.events.measureHistoryEvents.measureHistoryStorageEvents.measureHistoryLoaded import *
from tests.commons.commonTargetEventTests_s import *

class Test_measureHistoryLoaded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MeasureHistoryLoaded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MeasureHistoryLoaded
    target = MeasureHistoryTarget()
