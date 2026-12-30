"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.programmedTaskMonitorEvents.programmedTaskMonitorComparisonEvents.programmedTaskMonitorEqualityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskMonitorEqualityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskMonitorEqualityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskMonitorEqualityChecked
    target = ProgrammedTaskMonitorTarget()
