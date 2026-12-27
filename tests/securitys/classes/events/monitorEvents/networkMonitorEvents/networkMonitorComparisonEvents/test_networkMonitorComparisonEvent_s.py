"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.networkMonitorEvents.networkMonitorComparisonEvents.networkMonitorComparisonEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkMonitorComparisonEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkMonitorComparisonEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkMonitorComparisonEvent
    target = NetworkMonitorTarget()
