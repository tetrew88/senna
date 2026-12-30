"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerComparisonErrors.failedCheckProgrammedTaskManagerEquality import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckProgrammedTaskManagerEquality_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckProgrammedTaskManagerEquality

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckProgrammedTaskManagerEquality
    target = ProgrammedTaskManagerTarget()
