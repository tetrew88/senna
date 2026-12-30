"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskComparisonErrors.failedCheckProgrammedTaskDiff import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckProgrammedTaskDiff_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckProgrammedTaskDiff

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckProgrammedTaskDiff
    target = ProgrammedTaskTarget()
