"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_measureHistoryNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MeasureHistoryNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MeasureHistoryNotConform
    target = MeasureHistoryTarget()
