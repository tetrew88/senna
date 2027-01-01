"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.measureMonitorEvents.measureMonitorComparisonEvents.measureMonitorEqualityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_measureMonitorEqualityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MeasureMonitorEqualityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MeasureMonitorEqualityChecked
    target = MeasureMonitorTarget()