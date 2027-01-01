"""extra import"""
import unittest

"""core imports"""
from classes.events.measureHistoryEvents.measureHistoryStateEvents.measureHistoryDisabled import *
from tests.commons.commonTargetEventTests_f import *

class Test_measureHistoryDisabled_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MeasureHistoryDisabled

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MeasureHistoryDisabled
    target = MeasureHistoryTarget()
