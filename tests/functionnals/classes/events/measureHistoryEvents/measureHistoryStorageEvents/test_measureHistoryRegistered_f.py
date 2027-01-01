"""extra import"""
import unittest

"""core imports"""
from classes.events.measureHistoryEvents.measureHistoryStorageEvents.measureHistoryRegistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_measureHistoryRegistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MeasureHistoryRegistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MeasureHistoryRegistered
    target = MeasureHistoryTarget()
