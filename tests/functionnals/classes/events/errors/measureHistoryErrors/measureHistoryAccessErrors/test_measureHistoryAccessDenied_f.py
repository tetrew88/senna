"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryAccessErrors.measureHistoryAccessDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_measureHistoryAccessDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MeasureHistoryAccessDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MeasureHistoryAccessDenied
    target = MeasureHistoryTarget()
