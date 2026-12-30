"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorComparisonErrors.failedCheckProgrammedTaskMonitorDiff import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckProgrammedTaskMonitorDiff_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckProgrammedTaskMonitorDiff

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckProgrammedTaskMonitorDiff
    target = ProgrammedTaskMonitorTarget()
