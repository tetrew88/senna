"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.measureMonitorEvents.measureMonitorComparisonEvents.measureMonitorDiffChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_measureMonitorDiffChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MeasureMonitorDiffChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MeasureMonitorDiffChecked
    target = MeasureMonitorTarget()