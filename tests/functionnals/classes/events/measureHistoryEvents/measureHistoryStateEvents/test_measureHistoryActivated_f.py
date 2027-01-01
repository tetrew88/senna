"""extra import"""
import unittest

"""core imports"""
from classes.events.measureHistoryEvents.measureHistoryStateEvents.measureHistoryActivated import *
from tests.commons.commonTargetEventTests_f import *

class Test_measureHistoryActivated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MeasureHistoryActivated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MeasureHistoryActivated
    target = MeasureHistoryTarget()
