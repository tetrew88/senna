"""extra import"""
import unittest

"""core imports"""
from classes.events.measureHistoryEvents.measureHistoryLifeCycleEvents.measureHistoryUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_measureHistoryUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MeasureHistoryUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MeasureHistoryUpdated
    target = MeasureHistoryTarget()
