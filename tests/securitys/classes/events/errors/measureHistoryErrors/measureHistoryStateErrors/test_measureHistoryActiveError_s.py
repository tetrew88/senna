"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryStateErrors.measureHistoryActiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_measureHistoryActiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MeasureHistoryActiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MeasureHistoryActiveError
    target = MeasureHistoryTarget()
