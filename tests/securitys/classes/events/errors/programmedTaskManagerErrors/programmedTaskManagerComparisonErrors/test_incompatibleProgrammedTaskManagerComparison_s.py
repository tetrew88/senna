"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerComparisonErrors.incompatibleProgrammedTaskManagerComparison import *
from tests.commons.commonTargetEventTests_s import *

class Test_incompatibleProgrammedTaskManagerComparison_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the IncompatibleProgrammedTaskManagerComparison

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = IncompatibleProgrammedTaskManagerComparison
    target = ProgrammedTaskManagerTarget()
