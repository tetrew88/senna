"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_measureHistoryNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MeasureHistoryNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MeasureHistoryNotConform
    target = MeasureHistoryTarget()
