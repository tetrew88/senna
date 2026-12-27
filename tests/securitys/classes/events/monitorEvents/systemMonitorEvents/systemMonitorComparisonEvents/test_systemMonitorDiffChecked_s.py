"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.systemMonitorEvents.systemMonitorComparisonEvents.systemMonitorDiffChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemMonitorDiffChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemMonitorDiffChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemMonitorDiffChecked
    target = SystemMonitorTarget()
