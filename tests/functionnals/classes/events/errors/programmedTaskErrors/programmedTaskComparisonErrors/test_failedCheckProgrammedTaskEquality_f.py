"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskComparisonErrors.failedCheckProgrammedTaskEquality import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckProgrammedTaskEquality_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckProgrammedTaskEquality

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckProgrammedTaskEquality
    target = ProgrammedTaskTarget()
