"""extra import"""
import unittest

"""core imports"""
from classes.events.measureHistoryEvents.measureHistoryLifeCycleEvents.measureHistoryTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_f import *

class Test_measureHistoryTimeToLiveResetted_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MeasureHistoryTimeToLiveResetted

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MeasureHistoryTimeToLiveResetted
    target = MeasureHistoryTarget()
