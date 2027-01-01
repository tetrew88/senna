"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryStateErrors.measureHistoryLockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_measureHistoryLockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MeasureHistoryLockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MeasureHistoryLockedError
    target = MeasureHistoryTarget()
