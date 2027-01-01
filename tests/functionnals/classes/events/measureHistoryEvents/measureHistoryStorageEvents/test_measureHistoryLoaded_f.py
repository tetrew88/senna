"""extra import"""
import unittest

"""core imports"""
from classes.events.measureHistoryEvents.measureHistoryStorageEvents.measureHistoryLoaded import *
from tests.commons.commonTargetEventTests_f import *

class Test_measureHistoryLoaded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MeasureHistoryLoaded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MeasureHistoryLoaded
    target = MeasureHistoryTarget()
