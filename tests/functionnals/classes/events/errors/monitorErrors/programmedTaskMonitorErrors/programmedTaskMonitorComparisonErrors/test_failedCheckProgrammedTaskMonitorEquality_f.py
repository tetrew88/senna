"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorComparisonErrors.failedCheckProgrammedTaskMonitorEquality import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckProgrammedTaskMonitorEquality_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckProgrammedTaskMonitorEquality

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckProgrammedTaskMonitorEquality
    target = ProgrammedTaskMonitorTarget()
