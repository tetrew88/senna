"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.networkMonitorEvents.networkMonitorComparisonEvents.networkMonitorEqualityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkMonitorEqualityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkMonitorEqualityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkMonitorEqualityChecked
    target = NetworkMonitorTarget()
