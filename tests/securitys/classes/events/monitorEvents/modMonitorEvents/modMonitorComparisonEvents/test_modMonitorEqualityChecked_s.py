"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.modMonitorEvents.modMonitorComparisonEvents.modMonitorEqualityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_modMonitorEqualityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ModMonitorEqualityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ModMonitorEqualityChecked
    target = ModMonitorTarget()
