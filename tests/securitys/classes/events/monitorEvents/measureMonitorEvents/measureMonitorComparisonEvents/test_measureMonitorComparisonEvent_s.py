"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.measureMonitorEvents.measureMonitorComparisonEvents.measureMonitorComparisonEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_measureMonitorComparisonEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MeasureMonitorComparisonEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MeasureMonitorComparisonEvent
    target = MeasureMonitorTarget()