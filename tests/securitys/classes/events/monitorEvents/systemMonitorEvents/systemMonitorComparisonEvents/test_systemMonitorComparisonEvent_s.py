"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.systemMonitorEvents.systemMonitorComparisonEvents.systemMonitorComparisonEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemMonitorComparisonEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemMonitorComparisonEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemMonitorComparisonEvent
    target = SystemMonitorTarget()
