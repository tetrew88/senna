"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryStateErrors.failedChangeMeasureHistoryPriority import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeMeasureHistoryPriority_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeMeasureHistoryPriority

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeMeasureHistoryPriority
    target = MeasureHistoryTarget()
