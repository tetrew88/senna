"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.networkMonitorEvents.networkMonitorComparisonEvents.networkMonitorComparisonEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkMonitorComparisonEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkMonitorComparisonEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkMonitorComparisonEvent
    target = NetworkMonitorTarget()
