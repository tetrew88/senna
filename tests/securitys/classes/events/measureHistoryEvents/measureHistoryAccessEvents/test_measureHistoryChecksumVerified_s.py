"""extra import"""
import unittest

"""core imports"""
from classes.events.measureHistoryEvents.measureHistoryAccessEvents.measureHistoryChecksumVerified import *
from tests.commons.commonTargetEventTests_s import *

class Test_measureHistoryChecksumVerified_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MeasureHistoryChecksumVerified

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MeasureHistoryChecksumVerified
    target = MeasureHistoryTarget()
