"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.measureMonitorEvents.measureMonitorComparisonEvents.measureMonitorEqualityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_measureMonitorEqualityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MeasureMonitorEqualityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MeasureMonitorEqualityChecked
    target = MeasureMonitorTarget()