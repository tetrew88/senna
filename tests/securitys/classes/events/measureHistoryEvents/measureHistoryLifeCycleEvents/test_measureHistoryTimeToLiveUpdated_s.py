"""extra import"""
import unittest

"""core imports"""
from classes.events.measureHistoryEvents.measureHistoryLifeCycleEvents.measureHistoryTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_measureHistoryTimeToLiveUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MeasureHistoryTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MeasureHistoryTimeToLiveUpdated
    target = MeasureHistoryTarget()
