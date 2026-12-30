"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskComparisonErrors.failedCheckProgrammedTaskDiff import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckProgrammedTaskDiff_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckProgrammedTaskDiff

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckProgrammedTaskDiff
    target = ProgrammedTaskTarget()
