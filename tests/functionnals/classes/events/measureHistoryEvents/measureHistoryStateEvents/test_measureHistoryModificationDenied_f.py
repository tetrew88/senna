"""extra import"""
import unittest

"""core imports"""
from classes.events.measureHistoryEvents.measureHistoryStateEvents.measureHistoryModificationDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_measureHistoryModificationDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MeasureHistoryModificationDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MeasureHistoryModificationDenied
    target = MeasureHistoryTarget()
