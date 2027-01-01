"""extra import"""
import unittest

"""core imports"""
from classes.events.measureHistoryEvents.measureHistoryStorageEvents.measureHistoryStorageEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_measureHistoryStorageEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MeasureHistoryStorageEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MeasureHistoryStorageEvent
    target = MeasureHistoryTarget()
