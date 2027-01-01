"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryStateErrors.measureHistoryReadOnlyError import *
from tests.commons.commonTargetEventTests_f import *

class Test_measureHistoryReadOnlyError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MeasureHistoryReadOnlyError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MeasureHistoryReadOnlyError
    target = MeasureHistoryTarget()
