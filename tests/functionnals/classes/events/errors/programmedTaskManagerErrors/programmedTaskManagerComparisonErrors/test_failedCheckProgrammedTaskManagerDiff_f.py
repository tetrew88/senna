"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerComparisonErrors.failedCheckProgrammedTaskManagerDiff import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckProgrammedTaskManagerDiff_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckProgrammedTaskManagerDiff

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckProgrammedTaskManagerDiff
    target = ProgrammedTaskManagerTarget()
