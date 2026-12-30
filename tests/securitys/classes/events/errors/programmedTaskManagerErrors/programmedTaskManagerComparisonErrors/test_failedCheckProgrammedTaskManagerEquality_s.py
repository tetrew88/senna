"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerComparisonErrors.failedCheckProgrammedTaskManagerEquality import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckProgrammedTaskManagerEquality_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckProgrammedTaskManagerEquality

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckProgrammedTaskManagerEquality
    target = ProgrammedTaskManagerTarget()
