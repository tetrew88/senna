"""extra import"""
import unittest

"""core imports"""
from classes.events.measureHistoryEvents.measureHistoryStorageEvents.measureHistoryRegistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_measureHistoryRegistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MeasureHistoryRegistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MeasureHistoryRegistered
    target = MeasureHistoryTarget()
