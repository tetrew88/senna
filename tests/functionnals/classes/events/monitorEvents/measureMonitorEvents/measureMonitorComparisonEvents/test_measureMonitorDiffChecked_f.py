"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.measureMonitorEvents.measureMonitorComparisonEvents.measureMonitorDiffChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_measureMonitorDiffChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MeasureMonitorDiffChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MeasureMonitorDiffChecked
    target = MeasureMonitorTarget()