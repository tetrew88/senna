"""extra import"""
import unittest

"""core imports"""
from classes.events.measureHistoryEvents.measureHistoryStorageEvents.measureHistoryUnregistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_measureHistoryUnregistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MeasureHistoryUnregistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MeasureHistoryUnregistered
    target = MeasureHistoryTarget()
