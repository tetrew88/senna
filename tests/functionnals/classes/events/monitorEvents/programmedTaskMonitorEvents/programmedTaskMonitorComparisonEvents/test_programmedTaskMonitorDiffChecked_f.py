"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.programmedTaskMonitorEvents.programmedTaskMonitorComparisonEvents.programmedTaskMonitorDiffChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskMonitorDiffChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskMonitorDiffChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskMonitorDiffChecked
    target = ProgrammedTaskMonitorTarget()
