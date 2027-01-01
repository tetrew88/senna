"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryStateErrors.failedCheckMeasureHistoryConformity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckMeasureHistoryConformity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckMeasureHistoryConformity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckMeasureHistoryConformity
    target = MeasureHistoryTarget()
