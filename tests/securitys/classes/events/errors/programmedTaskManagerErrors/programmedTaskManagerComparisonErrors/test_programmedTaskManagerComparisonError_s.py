"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerComparisonErrors.programmedTaskManagerComparisonError import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskManagerComparisonError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskManagerComparisonError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskManagerComparisonError
    target = ProgrammedTaskManagerTarget()
