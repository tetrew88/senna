"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.systemMonitorEvents.systemMonitorComparisonEvents.systemMonitorDiffChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemMonitorDiffChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemMonitorDiffChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemMonitorDiffChecked
    target = SystemMonitorTarget()
