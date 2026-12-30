"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorComparisonErrors.incompatibleProgrammedTaskMonitorComparison import *
from tests.commons.commonTargetEventTests_f import *

class Test_incompatibleProgrammedTaskMonitorComparison_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the IncompatibleProgrammedTaskMonitorComparison

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = IncompatibleProgrammedTaskMonitorComparison
    target = ProgrammedTaskMonitorTarget()
