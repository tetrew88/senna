"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerComparisonErrors.incompatibleProgrammedTaskManagerComparison import *
from tests.commons.commonTargetEventTests_f import *

class Test_incompatibleProgrammedTaskManagerComparison_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the IncompatibleProgrammedTaskManagerComparison

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = IncompatibleProgrammedTaskManagerComparison
    target = ProgrammedTaskManagerTarget()
