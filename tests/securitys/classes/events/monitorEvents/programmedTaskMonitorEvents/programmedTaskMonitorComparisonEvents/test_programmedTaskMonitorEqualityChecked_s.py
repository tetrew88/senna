"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.programmedTaskMonitorEvents.programmedTaskMonitorComparisonEvents.programmedTaskMonitorEqualityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskMonitorEqualityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskMonitorEqualityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskMonitorEqualityChecked
    target = ProgrammedTaskMonitorTarget()
