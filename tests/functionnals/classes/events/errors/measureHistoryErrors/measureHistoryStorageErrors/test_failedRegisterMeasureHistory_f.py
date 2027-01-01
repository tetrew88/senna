"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryStorageErrors.failedRegisterMeasureHistory import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRegisterMeasureHistory_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRegisterMeasureHistory

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRegisterMeasureHistory
    target = MeasureHistoryTarget()
