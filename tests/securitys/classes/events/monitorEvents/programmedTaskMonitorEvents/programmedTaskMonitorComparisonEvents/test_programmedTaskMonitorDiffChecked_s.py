"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.programmedTaskMonitorEvents.programmedTaskMonitorComparisonEvents.programmedTaskMonitorDiffChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskMonitorDiffChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskMonitorDiffChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskMonitorDiffChecked
    target = ProgrammedTaskMonitorTarget()
