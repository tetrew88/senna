"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryStateErrors.measureHistoryPriorityError import *
from tests.commons.commonTargetEventTests_s import *

class Test_measureHistoryPriorityError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MeasureHistoryPriorityError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MeasureHistoryPriorityError
    target = MeasureHistoryTarget()
