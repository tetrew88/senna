"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.processMonitorComparisonEvents.processMonitorEqualityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_processMonitorEqualityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessMonitorEqualityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessMonitorEqualityChecked
    target = ProcessMonitorTarget()
