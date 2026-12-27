"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.monitorComparisonEvents.monitorEqualityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_monitorEqualityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MonitorEqualityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MonitorEqualityChecked
    target = MonitorTarget()
