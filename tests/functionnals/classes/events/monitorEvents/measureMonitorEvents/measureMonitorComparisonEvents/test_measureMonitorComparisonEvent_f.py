"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.measureMonitorEvents.measureMonitorComparisonEvents.measureMonitorComparisonEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_measureMonitorComparisonEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MeasureMonitorComparisonEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MeasureMonitorComparisonEvent
    target = MeasureMonitorTarget()