"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorComparisonErrors.failedCheckProgrammedTaskMonitorEquality import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckProgrammedTaskMonitorEquality_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckProgrammedTaskMonitorEquality

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckProgrammedTaskMonitorEquality
    target = ProgrammedTaskMonitorTarget()
