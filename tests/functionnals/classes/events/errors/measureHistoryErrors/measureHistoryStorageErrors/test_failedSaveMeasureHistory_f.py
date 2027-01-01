"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryStorageErrors.failedSaveMeasureHistory import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSaveMeasureHistory_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSaveMeasureHistory

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSaveMeasureHistory
    target = MeasureHistoryTarget()
