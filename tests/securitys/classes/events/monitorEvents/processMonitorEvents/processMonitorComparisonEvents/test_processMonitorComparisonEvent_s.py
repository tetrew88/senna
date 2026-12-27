"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.processMonitorComparisonEvents.processMonitorComparisonEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_processMonitorComparisonEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessMonitorComparisonEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessMonitorComparisonEvent
    target = ProcessMonitorTarget()
