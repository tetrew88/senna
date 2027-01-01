"""extra import"""
import unittest

"""core imports"""
from classes.events.measureHistoryEvents.measureHistoryAccessEvents.measureHistoryAccessEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_measureHistoryAccessEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MeasureHistoryAccessEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MeasureHistoryAccessEvent
    target = MeasureHistoryTarget()
