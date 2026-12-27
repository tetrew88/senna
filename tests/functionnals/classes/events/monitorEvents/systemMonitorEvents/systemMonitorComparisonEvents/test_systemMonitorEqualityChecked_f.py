"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.systemMonitorEvents.systemMonitorComparisonEvents.systemMonitorEqualityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemMonitorEqualityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemMonitorEqualityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemMonitorEqualityChecked
    target = SystemMonitorTarget()
