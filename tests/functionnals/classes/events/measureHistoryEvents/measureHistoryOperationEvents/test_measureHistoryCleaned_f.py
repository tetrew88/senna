"""extra import"""
import unittest

"""core imports"""
from classes.events.measureHistoryEvents.measureHistoryOperationEvents.measureHistoryCleaned import *
from tests.commons.commonTargetEventTests_f import *

class Test_measureHistoryCleaned_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MeasureHistoryCleaned

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MeasureHistoryCleaned
    target = MeasureHistoryTarget()
