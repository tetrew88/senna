"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryAttributeNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_measureHistoryAttributeNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MeasureHistoryAttributeNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MeasureHistoryAttributeNotConform
    target = MeasureHistoryTarget()
