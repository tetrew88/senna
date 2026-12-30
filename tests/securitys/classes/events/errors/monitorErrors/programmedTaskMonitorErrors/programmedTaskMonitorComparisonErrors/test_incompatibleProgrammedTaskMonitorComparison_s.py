"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorComparisonErrors.incompatibleProgrammedTaskMonitorComparison import *
from tests.commons.commonTargetEventTests_s import *

class Test_incompatibleProgrammedTaskMonitorComparison_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the IncompatibleProgrammedTaskMonitorComparison

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = IncompatibleProgrammedTaskMonitorComparison
    target = ProgrammedTaskMonitorTarget()
