"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryStateErrors.measureHistoryLockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_measureHistoryLockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MeasureHistoryLockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MeasureHistoryLockedError
    target = MeasureHistoryTarget()
