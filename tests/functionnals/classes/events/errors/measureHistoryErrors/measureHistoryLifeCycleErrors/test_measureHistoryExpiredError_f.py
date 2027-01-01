"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryLifeCycleErrors.measureHistoryExpiredError import *
from tests.commons.commonTargetEventTests_f import *

class Test_measureHistoryExpiredError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MeasureHistoryExpiredError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MeasureHistoryExpiredError
    target = MeasureHistoryTarget()
