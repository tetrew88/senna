"""extra import"""
import unittest

"""core imports"""
from classes.events.measureHistoryEvents.measureHistoryStorageEvents.measureHistoryUnregistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_measureHistoryUnregistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MeasureHistoryUnregistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MeasureHistoryUnregistered
    target = MeasureHistoryTarget()
