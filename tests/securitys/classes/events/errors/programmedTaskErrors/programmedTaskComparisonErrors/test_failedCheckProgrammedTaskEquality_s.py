"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskComparisonErrors.failedCheckProgrammedTaskEquality import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckProgrammedTaskEquality_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckProgrammedTaskEquality

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckProgrammedTaskEquality
    target = ProgrammedTaskTarget()
