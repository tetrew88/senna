"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskComparisonErrors.incompatibleProgrammedTaskComparison import *
from tests.commons.commonTargetEventTests_s import *

class Test_incompatibleProgrammedTaskComparison_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the IncompatibleProgrammedTaskComparison

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = IncompatibleProgrammedTaskComparison
    target = ProgrammedTaskTarget()
