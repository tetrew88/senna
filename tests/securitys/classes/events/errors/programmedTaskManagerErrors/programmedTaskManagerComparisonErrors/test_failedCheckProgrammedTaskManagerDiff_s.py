"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerComparisonErrors.failedCheckProgrammedTaskManagerDiff import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckProgrammedTaskManagerDiff_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckProgrammedTaskManagerDiff

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckProgrammedTaskManagerDiff
    target = ProgrammedTaskManagerTarget()
