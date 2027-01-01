"""extra import"""
import unittest

"""core imports"""
from classes.events.measureHistoryEvents.measureHistoryAccessEvents.measureHistoryChecksumVerified import *
from tests.commons.commonTargetEventTests_f import *

class Test_measureHistoryChecksumVerified_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MeasureHistoryChecksumVerified

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MeasureHistoryChecksumVerified
    target = MeasureHistoryTarget()
