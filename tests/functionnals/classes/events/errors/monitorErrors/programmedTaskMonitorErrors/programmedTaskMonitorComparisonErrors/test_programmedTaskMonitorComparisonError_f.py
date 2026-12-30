"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorComparisonErrors.programmedTaskMonitorComparisonError import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskMonitorComparisonError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskMonitorComparisonError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskMonitorComparisonError
    target = ProgrammedTaskMonitorTarget()
