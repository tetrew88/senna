"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryStateErrors.measureHistoryReadOnlyError import *
from tests.commons.commonTargetEventTests_s import *

class Test_measureHistoryReadOnlyError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MeasureHistoryReadOnlyError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MeasureHistoryReadOnlyError
    target = MeasureHistoryTarget()
