"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryStateErrors.measureHistoryInactiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_measureHistoryInactiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MeasureHistoryInactiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MeasureHistoryInactiveError
    target = MeasureHistoryTarget()
