"""extra import"""
import unittest

"""core imports"""
from classes.events.measureHistoryEvents.measureHistoryLifeCycleEvents.measureHistoryCreated import *
from tests.commons.commonTargetEventTests_f import *

class Test_measureHistoryCreated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MeasureHistoryCreated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MeasureHistoryCreated
    target = MeasureHistoryTarget()
