"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryStateErrors.measureHistoryStateError import *
from tests.commons.commonTargetEventTests_f import *

class Test_measureHistoryStateError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MeasureHistoryStateError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MeasureHistoryStateError
    target = MeasureHistoryTarget()
