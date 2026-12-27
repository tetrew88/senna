"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.processMonitorComparisonEvents.processMonitorDiffChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_processMonitorDiffChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessMonitorDiffChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessMonitorDiffChecked
    target = ProcessMonitorTarget()
