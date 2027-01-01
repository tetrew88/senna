"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryStateErrors.measureHistoryPriorityError import *
from tests.commons.commonTargetEventTests_f import *

class Test_measureHistoryPriorityError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MeasureHistoryPriorityError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MeasureHistoryPriorityError
    target = MeasureHistoryTarget()
