"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryStorageErrors.failedLoadMeasureHistory import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLoadMeasureHistory_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLoadMeasureHistory

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLoadMeasureHistory
    target = MeasureHistoryTarget()
