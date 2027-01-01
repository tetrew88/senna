"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryAccessErrors.measureHistoryAccessDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_measureHistoryAccessDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MeasureHistoryAccessDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MeasureHistoryAccessDenied
    target = MeasureHistoryTarget()
