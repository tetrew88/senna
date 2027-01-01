"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryStateErrors.failedCheckMeasureHistoryConformity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckMeasureHistoryConformity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckMeasureHistoryConformity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckMeasureHistoryConformity
    target = MeasureHistoryTarget()
