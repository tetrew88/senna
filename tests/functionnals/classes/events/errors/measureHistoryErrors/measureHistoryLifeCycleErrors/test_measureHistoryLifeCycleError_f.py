"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryLifeCycleErrors.measureHistoryLifeCycleError import *
from tests.commons.commonTargetEventTests_f import *

class Test_measureHistoryLifeCycleError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MeasureHistoryLifeCycleError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MeasureHistoryLifeCycleError
    target = MeasureHistoryTarget()
