"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryAttributeNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_measureHistoryAttributeNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MeasureHistoryAttributeNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MeasureHistoryAttributeNotConform
    target = MeasureHistoryTarget()
