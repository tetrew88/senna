"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.processMonitorComparisonEvents.processMonitorEqualityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_processMonitorEqualityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessMonitorEqualityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessMonitorEqualityChecked
    target = ProcessMonitorTarget()
