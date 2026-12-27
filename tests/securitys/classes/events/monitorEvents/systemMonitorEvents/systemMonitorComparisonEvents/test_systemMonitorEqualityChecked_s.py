"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.systemMonitorEvents.systemMonitorComparisonEvents.systemMonitorEqualityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemMonitorEqualityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemMonitorEqualityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemMonitorEqualityChecked
    target = SystemMonitorTarget()
