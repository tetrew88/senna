"""extra import"""
import unittest

"""core imports"""
from classes.events.measureHistoryEvents.measureHistoryLifeCycleEvents.measureHistoryTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_measureHistoryTimeToLiveUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MeasureHistoryTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MeasureHistoryTimeToLiveUpdated
    target = MeasureHistoryTarget()
