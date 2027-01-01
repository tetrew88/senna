"""extra import"""
import unittest

"""core imports"""
from classes.events.measureHistoryEvents.measureHistoryMetadataEvents.measureHistoryMetadataEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_measureHistoryMetadataEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MeasureHistoryMetadataEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MeasureHistoryMetadataEvent
    target = MeasureHistoryTarget()
