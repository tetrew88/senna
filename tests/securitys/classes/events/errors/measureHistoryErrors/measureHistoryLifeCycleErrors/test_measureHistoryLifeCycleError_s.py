"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryLifeCycleErrors.measureHistoryLifeCycleError import *
from tests.commons.commonTargetEventTests_s import *

class Test_measureHistoryLifeCycleError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MeasureHistoryLifeCycleError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MeasureHistoryLifeCycleError
    target = MeasureHistoryTarget()
