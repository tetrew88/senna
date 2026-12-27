"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.networkMonitorEvents.networkMonitorComparisonEvents.networkMonitorDiffChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkMonitorDiffChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkMonitorDiffChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkMonitorDiffChecked
    target = NetworkMonitorTarget()
