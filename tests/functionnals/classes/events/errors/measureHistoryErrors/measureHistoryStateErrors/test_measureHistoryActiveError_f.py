"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryStateErrors.measureHistoryActiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_measureHistoryActiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MeasureHistoryActiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MeasureHistoryActiveError
    target = MeasureHistoryTarget()
