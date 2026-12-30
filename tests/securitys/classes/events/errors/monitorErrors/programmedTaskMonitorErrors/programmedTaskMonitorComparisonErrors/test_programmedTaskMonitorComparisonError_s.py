"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorComparisonErrors.programmedTaskMonitorComparisonError import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskMonitorComparisonError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskMonitorComparisonError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskMonitorComparisonError
    target = ProgrammedTaskMonitorTarget()
