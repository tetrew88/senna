"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryAccessErrors.measureHistoryAccessError import *
from tests.commons.commonTargetEventTests_f import *

class Test_measureHistoryAccessError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MeasureHistoryAccessError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MeasureHistoryAccessError
    target = MeasureHistoryTarget()
